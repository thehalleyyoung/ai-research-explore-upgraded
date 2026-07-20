#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
STAMP = ROOT / "scripts" / "suite_stamp.py"

def main():
    reasons = []
    text = STAMP.read_text(encoding="utf-8")
    for needle in ("usefulness_score", "metrics_rollup", "--refresh-metrics", '"version": 2'):
        if needle not in text and "version\": 2" not in text and "'version': 2" not in text:
            if needle == '"version": 2':
                if "version\": 2" not in text and "version': 2" not in text and '"version": 2' not in text:
                    # check for version 2 assignment
                    if "version\": 2" not in text.replace(" ", "") and 'version": 2' not in text:
                        reasons.append("suite_stamp missing version 2")
            else:
                reasons.append(f"suite_stamp missing {needle}")
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        review = root / "evals" / "review"
        review.mkdir(parents=True)
        metrics = root / "metrics"
        metrics.mkdir()
        (metrics / "rollup.json").write_text(json.dumps({
            "decision": "PASS", "usefulness": {"usefulness_score": 66, "pass_rate": 1.0}
        }))
        (metrics / "usefulness_scorecard.json").write_text(json.dumps({
            "overall": 0.7, "decision": "PASS"
        }))
        harness = {"decision": "PASS", "results": [
            {"suite": "a", "decision": "PASS", "seconds": 0.1}
        ], "suites_run": 1, "suites_failed": 0}
        hpath = review / "harness.json"
        hpath.write_text(json.dumps(harness))
        proc = subprocess.run([
            sys.executable, str(STAMP), "--root", str(root),
            "--out-dir", str(review), "--harness-json", str(hpath),
        ], capture_output=True, text=True)
        try:
            payload = json.loads(proc.stdout or "{}")
        except json.JSONDecodeError:
            payload = {}
            reasons.append("stamp non-json")
        sc = payload.get("scorecard") or {}
        if sc.get("usefulness_score") != 66:
            reasons.append(f"expected usefulness_score 66 got {sc.get('usefulness_score')}")
        if sc.get("usefulness_overall") != 0.7:
            reasons.append(f"expected usefulness_overall 0.7 got {sc.get('usefulness_overall')}")
        if "metrics_rollup" not in sc:
            reasons.append("metrics_rollup not embedded")
    if not (ROOT / "references" / "scorecard_metrics_merge.md").is_file():
        reasons.append("missing docs")
    if "scorecard_metrics_merge" not in (ROOT / "SKILL.md").read_text() and "usefulness_score" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing scorecard metrics merge")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
