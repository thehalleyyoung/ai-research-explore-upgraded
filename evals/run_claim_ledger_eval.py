#!/usr/bin/env python3
"""Replay claim_ledger audit fixtures."""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "claim_ledger.py"
FIX = ROOT / "evals" / "fixtures" / "claim_ledger"
SPEC = json.loads((FIX / "expected.json").read_text())

def main() -> int:
    results = []
    ok_all = True
    for case in SPEC["cases"]:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(FIX / case["root"]), "audit"],
            capture_output=True, text=True,
        )
        try:
            payload = json.loads(proc.stdout or "{}")
            got = payload.get("decision", "FAIL")
        except json.JSONDecodeError:
            got, payload = "FAIL", {"stdout": proc.stdout, "stderr": proc.stderr}
        ok = got == case["expect"]
        ok_all = ok_all and ok
        results.append({"id": case["id"], "expect": case["expect"], "got": got, "ok": ok, "payload": payload})
    out = {"decision": "PASS" if ok_all else "FAIL", "results": results}
    print(json.dumps(out, indent=2))
    return 0 if ok_all else 1

if __name__ == "__main__":
    raise SystemExit(main())
