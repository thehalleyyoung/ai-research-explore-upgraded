#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    reasons = []
    cmp = (ROOT / "COMPARISON.md").read_text(encoding="utf-8")
    for needle in (
        "## Metrics & usefulness (T5)", "metrics_rollup.py", "usefulness_scorecard.py",
        "budget_track.py", "idea_hit_rate.py", "does **not** claim",
    ):
        if needle not in cmp and needle.replace("**", "") not in cmp.replace("**", ""):
            # allow either bold or plain for non-claim
            if "not claim" not in cmp.lower() and needle.startswith("does"):
                reasons.append(f"COMPARISON missing honest metrics non-claim")
            elif not needle.startswith("does"):
                reasons.append(f"COMPARISON missing {needle}")
    # softer check for non-claim
    if "not claim" not in cmp.lower() and "does **not** claim" not in cmp:
        if "What we still do" not in cmp:
            reasons.append("COMPARISON missing metrics non-claim section")
    ref = ROOT / "references" / "comparison_metrics.md"
    if not ref.is_file():
        reasons.append("missing comparison_metrics.md")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if "Metrics & usefulness" not in skill and "comparison_metrics" not in skill:
        reasons.append("SKILL should point to COMPARISON metrics")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
