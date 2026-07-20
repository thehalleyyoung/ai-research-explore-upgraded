#!/usr/bin/env python3
"""Run verify_gate fixtures; expect PASS/FAIL per expected.json."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "verify_gate.py"
FIX = ROOT / "evals" / "fixtures" / "verify_gate"
EXPECTED = FIX / "expected.json"


def main() -> int:
    spec = json.loads(EXPECTED.read_text(encoding="utf-8"))
    results = []
    ok_all = True
    for case in spec["cases"]:
        root = FIX / case["root"]
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root), *case.get("args", [])],
            capture_output=True,
            text=True,
        )
        try:
            payload = json.loads(proc.stdout or "{}")
            decision = payload.get("decision", "FAIL")
        except json.JSONDecodeError:
            decision = "FAIL"
            payload = {"raw": proc.stdout, "stderr": proc.stderr}
        expect = case["expect"]
        passed = decision == expect
        ok_all = ok_all and passed
        results.append(
            {
                "id": case["id"],
                "expect": expect,
                "got": decision,
                "ok": passed,
                "exit_code": proc.returncode,
                "payload": payload,
            }
        )
    out = {"decision": "PASS" if ok_all else "FAIL", "results": results}
    print(json.dumps(out, indent=2))
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
