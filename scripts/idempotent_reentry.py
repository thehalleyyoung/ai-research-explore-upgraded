#!/usr/bin/env python3
"""Idempotent re-entry guard: refuse duplicate phase work when checkpoint already ok."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from checkpoint import load_checkpoint, list_checkpoints  # type: ignore

PHASE_ORDER = ["init", "freeze", "explore", "verify", "audit", "done"]

def phase_index(phase: str) -> int:
    try:
        return PHASE_ORDER.index(phase)
    except ValueError:
        return -1

def decide(root: Path, requested_phase: str, force: bool = False) -> dict:
    try:
        cp = load_checkpoint(root, None)
    except FileNotFoundError:
        return {
            "decision": "PASS",
            "action": "proceed",
            "reason": "no checkpoint; first entry allowed",
            "requested_phase": requested_phase,
            "gate": "idempotent_reentry",
        }
    cur_phase = cp.get("phase") or "unknown"
    status = cp.get("status") or "unknown"
    findings = []
    if force:
        return {
            "decision": "PASS",
            "action": "proceed_forced",
            "reason": "--force set; idempotency bypassed",
            "checkpoint_id": cp.get("checkpoint_id"),
            "current_phase": cur_phase,
            "current_status": status,
            "requested_phase": requested_phase,
            "gate": "idempotent_reentry",
        }
    # If same phase already ok → skip (idempotent)
    if cur_phase == requested_phase and status == "ok":
        return {
            "decision": "SKIP",
            "action": "skip_already_complete",
            "reason": f"phase {requested_phase} already status=ok at checkpoint {cp.get('checkpoint_id')}",
            "checkpoint_id": cp.get("checkpoint_id"),
            "hint": "use --force to redo, or advance to next phase",
            "gate": "idempotent_reentry",
        }
    # If requesting an earlier phase than completed ok → refuse
    if status == "ok" and phase_index(requested_phase) >= 0 and phase_index(cur_phase) >= 0:
        if phase_index(requested_phase) < phase_index(cur_phase):
            return {
                "decision": "REFUSE",
                "action": "refuse_regression",
                "reason": f"refusing to re-enter {requested_phase} after completed {cur_phase}",
                "checkpoint_id": cp.get("checkpoint_id"),
                "hint": "resume forward only; or --force with explicit authorization",
                "gate": "idempotent_reentry",
            }
    # partial/failed/blocked on same phase → proceed (resume)
    if cur_phase == requested_phase and status in ("partial", "failed", "blocked"):
        return {
            "decision": "PASS",
            "action": "resume_same_phase",
            "reason": f"re-entering {requested_phase} with status={status}",
            "checkpoint_id": cp.get("checkpoint_id"),
            "cursor": cp.get("cursor") or {},
            "gate": "idempotent_reentry",
        }
    return {
        "decision": "PASS",
        "action": "proceed",
        "reason": f"advance or continue toward {requested_phase} from {cur_phase}/{status}",
        "checkpoint_id": cp.get("checkpoint_id"),
        "current_phase": cur_phase,
        "current_status": status,
        "requested_phase": requested_phase,
        "gate": "idempotent_reentry",
        "findings": findings,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Idempotent re-entry guard for campaign phases")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--phase", required=True, help="Phase the agent wants to enter")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args(argv)
    out = decide(args.root.resolve(), args.phase, force=args.force)
    print(json.dumps(out, indent=2))
    # SKIP and REFUSE are non-zero so shell pipelines can stop; PASS is 0
    if out["decision"] == "PASS":
        return 0
    if out["decision"] == "SKIP":
        return 3
    if out["decision"] == "REFUSE":
        return 4
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
