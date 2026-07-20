#!/usr/bin/env python3
"""Track latency/cost budgets for explore campaigns."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path

DEFAULT_BUDGET = {
    "max_wall_minutes": 120.0,
    "max_runs": 10,
    "max_ideas": 20,
    "max_estimated_usd": 25.0,
}

def load_budget(path: Path) -> dict:
    if path.is_file():
        data = json.loads(path.read_text(encoding="utf-8"))
        return {**DEFAULT_BUDGET, **data}
    return dict(DEFAULT_BUDGET)

def load_usage(path: Path) -> dict:
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {
        "wall_minutes": 0.0,
        "runs": 0,
        "ideas": 0,
        "estimated_usd": 0.0,
        "events": [],
    }

def check(budget: dict, usage: dict) -> dict:
    violations = []
    for key, used_key in (
        ("max_wall_minutes", "wall_minutes"),
        ("max_runs", "runs"),
        ("max_ideas", "ideas"),
        ("max_estimated_usd", "estimated_usd"),
    ):
        limit = float(budget.get(key, 0))
        used = float(usage.get(used_key, 0))
        if used > limit:
            violations.append({
                "code": "BUDGET_EXHAUSTED",
                "metric": used_key,
                "used": used,
                "limit": limit,
                "message": f"{used_key} {used} exceeds {key}={limit}",
            })
    ratios = {
        "wall_minutes": float(usage.get("wall_minutes", 0)) / max(float(budget.get("max_wall_minutes", 1)), 1e-9),
        "runs": float(usage.get("runs", 0)) / max(float(budget.get("max_runs", 1)), 1e-9),
        "ideas": float(usage.get("ideas", 0)) / max(float(budget.get("max_ideas", 1)), 1e-9),
        "estimated_usd": float(usage.get("estimated_usd", 0)) / max(float(budget.get("max_estimated_usd", 1)), 1e-9),
    }
    return {
        "decision": "PASS" if not violations else "FAIL",
        "gate": "budget_track",
        "version": 1,
        "budget": budget,
        "usage": {k: usage.get(k) for k in ("wall_minutes", "runs", "ideas", "estimated_usd")},
        "utilization": {k: round(v, 4) for k, v in ratios.items()},
        "violations": violations,
        "taxonomy": "BUDGET_EXHAUSTED" if violations else None,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Latency/cost budget tracking")
    sub = ap.add_subparsers(dest="cmd", required=True)
    init = sub.add_parser("init", help="Write default budget.json")
    init.add_argument("--root", type=Path, default=Path("."))
    init.add_argument("--max-wall-minutes", type=float, default=120.0)
    init.add_argument("--max-runs", type=int, default=10)
    init.add_argument("--max-ideas", type=int, default=20)
    init.add_argument("--max-estimated-usd", type=float, default=25.0)
    add = sub.add_parser("add", help="Add usage event")
    add.add_argument("--root", type=Path, default=Path("."))
    add.add_argument("--wall-minutes", type=float, default=0.0)
    add.add_argument("--runs", type=int, default=0)
    add.add_argument("--ideas", type=int, default=0)
    add.add_argument("--estimated-usd", type=float, default=0.0)
    add.add_argument("--note", default="")
    chk = sub.add_parser("check", help="Check usage vs budget")
    chk.add_argument("--root", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    root = args.root.resolve()
    metrics = root / "metrics"
    metrics.mkdir(parents=True, exist_ok=True)
    budget_path = metrics / "budget.json"
    usage_path = metrics / "usage.json"
    if args.cmd == "init":
        budget = {
            "max_wall_minutes": args.max_wall_minutes,
            "max_runs": args.max_runs,
            "max_ideas": args.max_ideas,
            "max_estimated_usd": args.max_estimated_usd,
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        budget_path.write_text(json.dumps(budget, indent=2) + "\n", encoding="utf-8")
        if not usage_path.is_file():
            usage_path.write_text(json.dumps(load_usage(usage_path), indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"decision": "PASS", "budget": budget, "path": str(budget_path)}, indent=2))
        return 0
    if args.cmd == "add":
        usage = load_usage(usage_path)
        usage["wall_minutes"] = float(usage.get("wall_minutes", 0)) + args.wall_minutes
        usage["runs"] = int(usage.get("runs", 0)) + args.runs
        usage["ideas"] = int(usage.get("ideas", 0)) + args.ideas
        usage["estimated_usd"] = float(usage.get("estimated_usd", 0)) + args.estimated_usd
        usage.setdefault("events", []).append({
            "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "wall_minutes": args.wall_minutes,
            "runs": args.runs,
            "ideas": args.ideas,
            "estimated_usd": args.estimated_usd,
            "note": args.note,
        })
        usage_path.write_text(json.dumps(usage, indent=2) + "\n", encoding="utf-8")
        # also write latency snapshot
        latency = {
            "wall_minutes": usage["wall_minutes"],
            "runs": usage["runs"],
            "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        (metrics / "latency.json").write_text(json.dumps(latency, indent=2) + "\n", encoding="utf-8")
        report = check(load_budget(budget_path), usage)
        report["path"] = str(usage_path)
        print(json.dumps(report, indent=2))
        return 0 if report["decision"] == "PASS" else 1
    if args.cmd == "check":
        report = check(load_budget(budget_path), load_usage(usage_path))
        print(json.dumps(report, indent=2))
        return 0 if report["decision"] == "PASS" else 1
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
