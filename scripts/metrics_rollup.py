#!/usr/bin/env python3
"""Roll up explore/eval usefulness metrics into a single JSON report."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
from typing import Any

def _load(path: Path) -> Any:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {"_error": "json_decode_failed", "path": str(path)}

def rollup(root: Path, harness_json: Path | None = None, scorecard_json: Path | None = None) -> dict:
    review = root / "evals" / "review"
    harness = _load(harness_json or (review / "harness.json"))
    scorecard = _load(scorecard_json or (review / "scorecard.json"))
    stamp = _load(review / "suite_stamp.json")
    state = _load(root / "campaign_state.json")
    budgets = _load(root / "metrics" / "budget.json")
    hitrate = _load(root / "metrics" / "idea_hit_rate.json")
    latency = _load(root / "metrics" / "latency.json")

    suites = []
    if isinstance(harness, dict):
        suites = harness.get("results") or harness.get("suites") or []
    passed = sum(1 for s in suites if isinstance(s, dict) and s.get("decision") == "PASS")
    failed = sum(1 for s in suites if isinstance(s, dict) and s.get("decision") == "FAIL")
    skipped = sum(1 for s in suites if isinstance(s, dict) and s.get("decision") == "SKIP")
    total = len(suites) if suites else (scorecard or {}).get("total", 0) if isinstance(scorecard, dict) else 0
    if isinstance(scorecard, dict) and not suites:
        passed = scorecard.get("passed", passed)
        failed = scorecard.get("failed", failed)
        skipped = scorecard.get("skipped", skipped)
        total = scorecard.get("total", total)

    pass_rate = round(passed / max(total, 1), 4) if total else None
    usefulness = {
        "pass_rate": pass_rate,
        "suites_passed": passed,
        "suites_failed": failed,
        "suites_skipped": skipped,
        "suites_total": total,
        "has_scorecard": isinstance(scorecard, dict),
        "has_budget": isinstance(budgets, dict),
        "has_hit_rate": isinstance(hitrate, dict),
        "has_latency": isinstance(latency, dict),
        "campaign_phase": (state or {}).get("phase") if isinstance(state, dict) else None,
        "campaign_status": (state or {}).get("status") if isinstance(state, dict) else None,
    }
    # simple usefulness score 0-100
    score = 0.0
    if pass_rate is not None:
        score += 50.0 * pass_rate
    if usefulness["has_budget"]:
        score += 10
    if usefulness["has_hit_rate"]:
        score += 15
        if isinstance(hitrate, dict) and hitrate.get("hit_rate") is not None:
            score += 15 * float(hitrate["hit_rate"])
    if usefulness["has_latency"]:
        score += 10
    usefulness["usefulness_score"] = round(min(score, 100.0), 2)

    return {
        "decision": "PASS" if failed == 0 else "FAIL",
        "gate": "metrics_rollup",
        "version": 1,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "root": str(root),
        "usefulness": usefulness,
        "inputs": {
            "harness": bool(harness),
            "scorecard": bool(scorecard),
            "stamp": bool(stamp),
            "campaign_state": bool(state),
            "budget": bool(budgets),
            "hit_rate": bool(hitrate),
            "latency": bool(latency),
        },
        "scorecard": scorecard,
        "budget": budgets,
        "idea_hit_rate": hitrate,
        "latency": latency,
        "campaign_state": state,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Roll up usefulness metrics")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--harness-json", type=Path, default=None)
    ap.add_argument("--scorecard-json", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=None, help="Write rollup JSON (default metrics/rollup.json)")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    report = rollup(root, args.harness_json, args.scorecard_json)
    out = args.out or (root / "metrics" / "rollup.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    report["out"] = str(out)
    print(json.dumps(report, indent=2))
    return 0 if report["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
