#!/usr/bin/env python3
"""Resume a campaign from the latest (or specified) checkpoint with safety checks."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

# Reuse checkpoint helpers
sys.path.insert(0, str(Path(__file__).resolve().parent))
from checkpoint import load_checkpoint, list_checkpoints, checkpoint_dir  # type: ignore

def artifact_health(root: Path, artifacts: dict) -> list[dict]:
    findings = []
    for key, rel in (artifacts or {}).items():
        p = Path(rel)
        if not p.is_absolute():
            p = root / rel
        ok = p.exists()
        findings.append({"artifact": key, "path": str(p), "ok": ok,
                         "message": None if ok else f"missing artifact for resume: {key} -> {p}"})
    return findings

def plan_resume(root: Path, checkpoint: dict) -> dict:
    phase = checkpoint.get("phase") or "unknown"
    status = checkpoint.get("status") or "unknown"
    arts = artifact_health(root, checkpoint.get("artifacts") or {})
    missing = [a for a in arts if not a["ok"]]
    actions = []
    blockers = []
    if status == "failed":
        blockers.append("last checkpoint status=failed; inspect failure object before resume")
        actions.append("review checkpoint.failure then either repair artifacts or start a new phase")
    if status == "blocked":
        blockers.append("last checkpoint status=blocked; resolve human/anchor blockers")
        actions.append("clear blockers then checkpoint write --status ok")
    if missing:
        blockers.append(f"{len(missing)} artifact path(s) missing")
        actions.append("run partial artifact recovery or re-generate missing outputs")
    # phase-specific next steps
    nxt = {
        "freeze": ["validate campaign schema", "baseline_freeze_check write-freeze", "checkpoint write --phase freeze --status ok"],
        "explore": ["orchestrate_explore from cursor", "write_outputs", "checkpoint write --phase explore"],
        "verify": ["verify_phase / pre_done_status", "checkpoint write --phase verify --status ok"],
        "audit": ["claim_ledger audit", "scientific_claim_audit"],
    }.get(phase, ["inspect checkpoint.cursor and continue manually"])
    if not blockers:
        actions.extend(nxt)
    return {
        "decision": "PASS" if not blockers else "BLOCKED",
        "phase": phase,
        "status": status,
        "cursor": checkpoint.get("cursor") or {},
        "artifact_findings": arts,
        "blockers": blockers,
        "actions": actions,
        "checkpoint_id": checkpoint.get("checkpoint_id"),
        "gate": "resume_campaign",
        "version": 1,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Resume campaign from checkpoint")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--id", default=None, help="Checkpoint id (default: LATEST)")
    ap.add_argument("--json-plan-only", action="store_true",
                    help="Only emit plan; do not mutate state")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    try:
        cp = load_checkpoint(root, args.id)
    except FileNotFoundError as e:
        print(json.dumps({
            "decision": "FAIL",
            "error": str(e),
            "hint": "Run scripts/checkpoint.py write first, or pass --id",
            "gate": "resume_campaign",
        }, indent=2))
        return 1
    plan = plan_resume(root, cp)
    plan["json_plan_only"] = True
    print(json.dumps(plan, indent=2))
    # resume_campaign is plan-only by default (safe); agents execute actions
    return 0 if plan["decision"] in ("PASS", "BLOCKED") else 1

if __name__ == "__main__":
    raise SystemExit(main())
