#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "metrics_dashboard.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "metrics").mkdir()
        (root / "metrics" / "rollup.json").write_text(json.dumps({
            "decision": "PASS",
            "usefulness": {"usefulness_score": 72, "pass_rate": 1.0,
                           "suites_passed": 3, "suites_failed": 0, "suites_skipped": 0, "suites_total": 3,
                           "has_budget": True, "has_hit_rate": True, "has_latency": False}
        }))
        (root / "metrics" / "usefulness_scorecard.json").write_text(json.dumps({
            "overall": 0.8, "decision": "PASS", "threshold": 0.6,
            "dimensions": [{"id": "verification", "score": 1.0, "detail": "ok"}]
        }))
        proc = subprocess.run([sys.executable, str(SCR), "--root", str(root)],
                              capture_output=True, text=True)
        payload = json.loads(proc.stdout or "{}")
        dash = root / "metrics" / "DASHBOARD.md"
        if payload.get("decision") != "PASS" or not dash.is_file():
            reasons.append(f"dashboard write failed {payload}")
        text = dash.read_text() if dash.is_file() else ""
        for needle in ("Usefulness score", "Dimensions", "Honesty", "72"):
            if needle not in text:
                reasons.append(f"dashboard missing {needle}")
    if not (ROOT / "references" / "metrics_dashboard.md").is_file():
        reasons.append("missing docs")
    if not (ROOT / "references" / "metrics_dashboard_template.md").is_file():
        reasons.append("missing template")
    if "metrics_dashboard.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing metrics_dashboard")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
