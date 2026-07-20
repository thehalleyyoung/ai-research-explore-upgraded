#!/usr/bin/env python3
"""Render metrics/DASHBOARD.md from rollup + usefulness scorecard."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
import subprocess, sys

def load(path: Path):
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))

def render(root: Path, rollup: dict | None, card: dict | None) -> str:
    u = (rollup or {}).get("usefulness") or {}
    lines = [
        "# Explore usefulness dashboard",
        "",
        f"_Generated {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}_",
        "",
        "## Headline",
        "",
        f"- Rollup decision: **{(rollup or {}).get('decision', 'n/a')}**",
        f"- Usefulness score (rollup): **{u.get('usefulness_score', 'n/a')}** / 100",
        f"- Scorecard overall: **{(card or {}).get('overall', 'n/a')}** (threshold {(card or {}).get('threshold', 0.6)})",
        f"- Scorecard decision: **{(card or {}).get('decision', 'n/a')}**",
        "",
        "## Suites",
        "",
        f"| Passed | Failed | Skipped | Total | Pass rate |",
        f"|--------|--------|---------|-------|-----------|",
        f"| {u.get('suites_passed')} | {u.get('suites_failed')} | {u.get('suites_skipped')} | {u.get('suites_total')} | {u.get('pass_rate')} |",
        "",
        "## Dimensions",
        "",
    ]
    dims = (card or {}).get("dimensions") or []
    if dims:
        lines += ["| Dimension | Score | Detail |", "|-----------|-------|--------|"]
        for d in dims:
            lines.append(f"| {d.get('id')} | {d.get('score')} | {d.get('detail')} |")
    else:
        lines.append("_No usefulness_scorecard.json — run usefulness_scorecard.py_")
    lines += [
        "",
        "## Inputs present",
        "",
        f"- budget: `{u.get('has_budget')}`",
        f"- hit_rate: `{u.get('has_hit_rate')}`",
        f"- latency: `{u.get('has_latency')}`",
        f"- campaign phase/status: `{u.get('campaign_phase')}` / `{u.get('campaign_status')}`",
        "",
        "## Raw pointers",
        "",
        "- `metrics/rollup.json`",
        "- `metrics/usefulness_scorecard.json`",
        "- `metrics/budget.json` / `usage.json` / `latency.json`",
        "- `metrics/idea_hit_rate.json`",
        "",
        "## Honesty",
        "",
        "This dashboard measures packaging usefulness, not novelty or SOTA.",
        "",
    ]
    return "\n".join(lines)

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Write metrics/DASHBOARD.md")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--refresh", action="store_true", help="Run rollup + scorecard first")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    if args.refresh:
        subprocess.run([sys.executable, str(root / "scripts" / "metrics_rollup.py"), "--root", str(root)],
                       capture_output=True)
        subprocess.run([sys.executable, str(root / "scripts" / "usefulness_scorecard.py"), "--root", str(root)],
                       capture_output=True)
    rollup = load(root / "metrics" / "rollup.json")
    card = load(root / "metrics" / "usefulness_scorecard.json")
    md = render(root, rollup, card)
    out = args.out or (root / "metrics" / "DASHBOARD.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    # also ship a committed template under references for empty state
    print(json.dumps({"decision": "PASS", "out": str(out), "bytes": len(md)}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
