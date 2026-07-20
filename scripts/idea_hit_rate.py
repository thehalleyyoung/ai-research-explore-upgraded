#!/usr/bin/env python3
"""Compute idea hit-rate metrics from ranking + execution evidence."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path

def load_json(path: Path):
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))

def compute(ideas: list[dict], executed_ids: set[str], improved_ids: set[str]) -> dict:
    total = len(ideas)
    executed = [i for i in ideas if str(i.get("id")) in executed_ids]
    improved = [i for i in ideas if str(i.get("id")) in improved_ids]
    hit_rate = (len(improved) / max(len(executed), 1)) if executed else 0.0
    exec_rate = (len(executed) / max(total, 1)) if total else 0.0
    return {
        "decision": "PASS",
        "gate": "idea_hit_rate",
        "version": 1,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "ideas_total": total,
        "ideas_executed": len(executed),
        "ideas_improved": len(improved),
        "exec_rate": round(exec_rate, 4),
        "hit_rate": round(hit_rate, 4),
        "improved_ids": sorted(improved_ids),
        "executed_ids": sorted(executed_ids),
        "definition": {
            "hit_rate": "ideas_improved / max(ideas_executed, 1)",
            "improved": "executed idea with positive evidence flag or metric_delta > 0",
        },
    }

def extract_from_rank(rank: dict) -> list[dict]:
    if not isinstance(rank, dict):
        return []
    for key in ("ideas", "ranked_ideas", "candidates"):
        if isinstance(rank.get(key), list):
            return rank[key]
    return []

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Idea hit-rate metrics")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--rank-json", type=Path, default=None,
                    help="IDEA_RANK.json path (default explore_outputs/IDEA_RANK.json)")
    ap.add_argument("--executed-id", action="append", default=[], help="Executed idea id (repeatable)")
    ap.add_argument("--improved-id", action="append", default=[], help="Improved idea id (repeatable)")
    ap.add_argument("--evidence-json", type=Path, default=None,
                    help="Optional JSON list[{id, executed, improved, metric_delta}]")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    rank_path = args.rank_json or (root / "explore_outputs" / "IDEA_RANK.json")
    rank = load_json(rank_path) or {}
    ideas = extract_from_rank(rank)
    executed = set(args.executed_id)
    improved = set(args.improved_id)
    if args.evidence_json and args.evidence_json.is_file():
        evidence = json.loads(args.evidence_json.read_text(encoding="utf-8"))
        if isinstance(evidence, list):
            for row in evidence:
                iid = str(row.get("id"))
                if not ideas:
                    ideas.append({"id": iid})
                if row.get("executed") or float(row.get("metric_delta") or 0) != 0:
                    executed.add(iid)
                if row.get("improved") or float(row.get("metric_delta") or 0) > 0:
                    improved.add(iid)
                    executed.add(iid)
    if not ideas and (executed or improved):
        ideas = [{"id": i} for i in sorted(executed | improved)]
    report = compute(ideas, executed, improved)
    out = args.out or (root / "metrics" / "idea_hit_rate.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    report["out"] = str(out)
    print(json.dumps(report, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
