#!/usr/bin/env python3
"""Validate suite_stamp from precomputed harness JSON (no full harness recursion)."""
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "evals" / "fixtures" / "suite_stamp"
SPEC = json.loads((FIX / "expected_keys.json").read_text())
SCRIPT = ROOT / "scripts" / "suite_stamp.py"

def run_case(name: str, harness: Path, expect: str) -> dict:
    outd = Path(tempfile.mkdtemp())
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(ROOT), "--out-dir", str(outd),
         "--harness-json", str(harness)],
        capture_output=True, text=True,
    )
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        return {"id": name, "expect": expect, "got": "FAIL", "ok": False, "reasons": ["stdout not JSON"]}
    reasons = []
    sc = payload.get("scorecard") or {}
    st = payload.get("stamp") or {}
    for k in SPEC["scorecard_keys"]:
        if k not in sc:
            reasons.append(f"scorecard missing {k}")
    for k in SPEC["stamp_keys"]:
        if k not in st:
            reasons.append(f"stamp missing {k}")
    got = payload.get("decision", "FAIL")
    if got != expect:
        reasons.append(f"decision {got} != {expect}")
    if not (outd / "suite_stamp.json").is_file() or not (outd / "scorecard.json").is_file():
        reasons.append("output files missing")
    ok = not reasons
    return {"id": name, "expect": expect, "got": got, "ok": ok, "reasons": reasons, "payload": payload}

def main() -> int:
    results = [
        run_case("pass_harness", FIX / "sample_harness.json", "PASS"),
        run_case("fail_harness", FIX / "sample_harness_fail.json", "FAIL"),
    ]
    ok_all = all(r["ok"] for r in results)
    print(json.dumps({"decision": "PASS" if ok_all else "FAIL", "results": results}, indent=2))
    return 0 if ok_all else 1

if __name__ == "__main__":
    raise SystemExit(main())
