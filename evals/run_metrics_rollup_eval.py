#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "metrics_rollup.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        review = root / "evals" / "review"
        review.mkdir(parents=True)
        (review / "scorecard.json").write_text(json.dumps({
            "passed": 2, "failed": 0, "skipped": 0, "total": 2, "pass_rate": 1.0, "decision": "PASS"
        }))
        proc = subprocess.run([sys.executable, str(SCR), "--root", str(root)],
                              capture_output=True, text=True)
        payload = json.loads(proc.stdout or "{}")
        if payload.get("decision") != "PASS":
            reasons.append(f"expected PASS got {payload.get('decision')}")
        if not (root / "metrics" / "rollup.json").is_file():
            reasons.append("rollup.json not written")
        u = payload.get("usefulness") or {}
        if u.get("usefulness_score") is None:
            reasons.append("missing usefulness_score")
    if not (ROOT / "references" / "metrics_rollup.md").is_file():
        reasons.append("missing docs")
    if "metrics_rollup.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing metrics_rollup")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
