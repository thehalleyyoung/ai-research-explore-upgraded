#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "usefulness_scorecard.py"

def main():
    reasons = []
    proc = subprocess.run([sys.executable, str(SCR), "--root", str(ROOT), "--run-rollup",
                           "--out", str(ROOT / "evals" / "review" / "usefulness_scorecard.json")],
                          capture_output=True, text=True)
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        payload = {}
        reasons.append("non-json scorecard")
    if "overall" not in payload or "dimensions" not in payload:
        reasons.append(f"missing fields {payload}")
    ids = {d.get("id") for d in payload.get("dimensions") or []}
    for need in ("verification", "resumability", "install_ux", "measurability", "honesty"):
        if need not in ids:
            reasons.append(f"missing dimension {need}")
    if not (ROOT / "references" / "usefulness_scorecard.md").is_file():
        reasons.append("missing docs")
    if "usefulness_scorecard.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing usefulness_scorecard")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons, "overall": payload.get("overall")}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
