#!/usr/bin/env python3
"""Run the pre-done verify suite and print a consolidated status board."""
from __future__ import annotations
import argparse, json, subprocess, sys
from pathlib import Path

GATES = [
    ("baseline_freeze", ["baseline_freeze_check.py", "check"], False),
    ("artifact_completeness", ["artifact_completeness.py"], True),
    ("comparability", ["comparability_check.py"], True),
    ("smoke", ["smoke_gate.py"], False),
    ("claim_ledger", ["claim_ledger.py", "audit"], False),
    ("scientific_claim_audit", ["scientific_claim_audit.py"], False),
    ("literature_contrast", ["literature_contrast_gate.py"], False),
    ("verify_gate", ["verify_gate.py"], True),
]

def run_gate(scripts: Path, root: Path, argv: list[str]) -> dict:
    cmd = [sys.executable, str(scripts / argv[0]), "--root", str(root), *argv[1:]]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    try:
        payload = json.loads(proc.stdout or "{}")
        decision = payload.get("decision", "FAIL")
    except json.JSONDecodeError:
        payload = {"stdout": proc.stdout, "stderr": proc.stderr}
        decision = "FAIL"
    return {"decision": decision, "exit_code": proc.returncode, "payload": payload, "cmd": cmd}

def main(argv=None)->int:
    ap=argparse.ArgumentParser(description="Pre-done verify status board")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--strict", action="store_true", help="Require optional gates too")
    args=ap.parse_args(argv)
    root=args.root.resolve()
    scripts = Path(__file__).resolve().parent
    board = []
    blocking_fail = False
    for name, argv_tail, required in GATES:
        # skip optional if artifact clearly absent and not strict
        if not required and not args.strict:
            # still run; treat missing-only as SKIP when reasons mention missing
            result = run_gate(scripts, root, argv_tail)
            reasons = (result.get("payload") or {}).get("reasons") or []
            missing_only = reasons and all("missing" in str(r).lower() or "too short" in str(r).lower() for r in reasons)
            if missing_only and result["decision"] == "FAIL":
                board.append({"gate": name, "decision": "SKIP", "required": False, "detail": reasons})
                continue
        else:
            result = run_gate(scripts, root, argv_tail)
        entry = {"gate": name, "decision": result["decision"], "required": required or args.strict,
                 "detail": (result.get("payload") or {}).get("reasons") or []}
        board.append(entry)
        if entry["decision"] == "FAIL" and entry["required"]:
            blocking_fail = True
        if args.strict and entry["decision"] == "FAIL":
            blocking_fail = True
    # required gates always block
    for entry in board:
        if entry["gate"] in {"artifact_completeness","comparability","verify_gate"} and entry["decision"]=="FAIL":
            blocking_fail = True
    out = {"decision": "FAIL" if blocking_fail else "PASS", "board": board, "gate": "pre_done_status", "version": 1}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
