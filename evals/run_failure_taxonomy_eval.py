#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "classify_failure.py"

def classify(msg):
    p = subprocess.run([sys.executable, str(SCR), "--message", msg], capture_output=True, text=True)
    return json.loads(p.stdout or "{}")

def main():
    reasons = []
    cases = [
        ("smoke_gate decision=FAIL", "SMOKE_FAIL"),
        ("missing artifact for resume", "ARTIFACT_MISSING"),
        ("baseline freeze drift detected", "BASELINE_DRIFT"),
        ("human checkpoint required", "HUMAN_BLOCKED"),
        ("totally weird boom", "UNKNOWN"),
    ]
    for msg, code in cases:
        out = classify(msg)
        got = (out.get("failure") or {}).get("code")
        if got != code:
            reasons.append(f"{msg!r} expected {code} got {got}")
    ref = ROOT / "references" / "failure_taxonomy.md"
    if not ref.is_file() or "ANCHOR_MISSING" not in ref.read_text():
        reasons.append("missing failure_taxonomy.md content")
    if "failure_taxonomy" not in (ROOT / "SKILL.md").read_text() and "classify_failure" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing taxonomy pointer")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
