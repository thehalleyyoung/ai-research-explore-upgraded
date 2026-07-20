#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ROLL = ROOT / "scripts" / "metrics_rollup.py"
CARD = ROOT / "scripts" / "usefulness_scorecard.py"
WITH = ROOT / "evals" / "fixtures" / "metrics" / "with_metrics"
WITHOUT = ROOT / "evals" / "fixtures" / "metrics" / "without_metrics"

def main():
    reasons = []
    # with metrics: rollup should see budget/hit/latency
    w = subprocess.run([sys.executable, str(ROLL), "--root", str(WITH),
                        "--out", str(WITH / "metrics" / "rollup.json")],
                       capture_output=True, text=True)
    wp = json.loads(w.stdout or "{}")
    u = wp.get("usefulness") or {}
    if not u.get("has_budget") or not u.get("has_hit_rate") or not u.get("has_latency"):
        reasons.append(f"with fixture missing metric flags {u}")
    if (u.get("usefulness_score") or 0) < 40:
        reasons.append(f"with fixture usefulness_score too low {u.get('usefulness_score')}")
    # without: rollup still works
    wo = subprocess.run([sys.executable, str(ROLL), "--root", str(WITHOUT),
                         "--out", str(WITHOUT / "metrics" / "rollup.json")],
                        capture_output=True, text=True)
    wop = json.loads(wo.stdout or "{}")
    uo = wop.get("usefulness") or {}
    if uo.get("has_budget") or uo.get("has_hit_rate"):
        reasons.append("without fixture should not have budget/hit flags")
    # scorecard on package root should still work
    if not (ROOT / "references" / "metrics_fixtures.md").is_file():
        reasons.append("missing metrics_fixtures.md")
    skill = (ROOT / "SKILL.md").read_text()
    if "with_metrics" not in skill and "metrics fixtures" not in skill.lower():
        reasons.append("SKILL missing metrics fixtures pointer")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons,
           "with_score": u.get("usefulness_score"), "without_score": uo.get("usefulness_score")}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
