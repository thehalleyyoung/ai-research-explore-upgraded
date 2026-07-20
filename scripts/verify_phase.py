#!/usr/bin/env python3
"""Verify phase wrapper for explore campaigns (orchestrator-compatible).

Invokes artifact completeness, comparability, optional smoke/ledger, and
verify_gate. Intended as the final phase before campaign closeout — callable
from agents or from orchestrate_explore wrappers without promising novelty.
"""
from __future__ import annotations
import argparse, json, subprocess, sys
from pathlib import Path
from typing import Any

def _run(script: Path, args: list[str]) -> dict[str, Any]:
    proc = subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True)
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        payload = {"decision": "FAIL", "raw_stdout": proc.stdout, "stderr": proc.stderr}
    payload.setdefault("decision", "FAIL")
    payload["_exit_code"] = proc.returncode
    payload["_script"] = str(script)
    return payload

def run_verify_phase(root: Path, *, require_smoke: bool = False, require_ledger: bool = False) -> dict[str, Any]:
    scripts = Path(__file__).resolve().parent
    steps = []
    order = [
        ("artifact_completeness", scripts/"artifact_completeness.py", ["--root", str(root)]),
        ("comparability_check", scripts/"comparability_check.py", ["--root", str(root)]),
    ]
    if require_smoke:
        order.append(("smoke_gate", scripts/"smoke_gate.py", ["--root", str(root)]))
    if require_ledger:
        order.append(("claim_ledger_audit", scripts/"claim_ledger.py", ["--root", str(root), "audit"]))
    vg_args = ["--root", str(root)]
    if require_smoke: vg_args.append("--require-smoke")
    if require_ledger: vg_args.append("--require-claim-ledger")
    order.append(("verify_gate", scripts/"verify_gate.py", vg_args))

    all_pass = True
    for name, script, argv in order:
        if not script.is_file():
            steps.append({"name": name, "decision": "FAIL", "reasons": [f"missing script {script}"]})
            all_pass = False
            continue
        payload = _run(script, argv)
        steps.append({"name": name, "decision": payload.get("decision"), "reasons": payload.get("reasons") or [], "payload": payload})
        if payload.get("decision") != "PASS":
            all_pass = False

    # also emit pre_done board when available
    pre = scripts/"pre_done_status.py"
    pre_payload = None
    if pre.is_file():
        pre_payload = _run(pre, ["--root", str(root)])

    out = {
        "decision": "PASS" if all_pass else "FAIL",
        "steps": steps,
        "pre_done": pre_payload,
        "root": str(root),
        "gate": "verify_phase",
        "version": 1,
    }
    report = root / "explore_outputs" / "VERIFY_PHASE_REPORT.json"
    if (root / "explore_outputs").is_dir():
        report.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
        out["report"] = str(report)
    return out

def main(argv=None)->int:
    ap=argparse.ArgumentParser(description="Explore verify phase wrapper")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--require-smoke", action="store_true")
    ap.add_argument("--require-claim-ledger", action="store_true")
    args=ap.parse_args(argv)
    out=run_verify_phase(args.root.resolve(), require_smoke=args.require_smoke, require_ledger=args.require_claim_ledger)
    print(json.dumps(out, indent=2))
    return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
