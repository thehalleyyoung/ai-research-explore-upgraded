#!/usr/bin/env python3
"""Deterministic idea ranking replay for offline evals."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

def score_idea(idea: dict) -> float:
    """Higher is better. Pure function of declared fields — no LLM."""
    gain = float(idea.get("expected_gain", 0) or 0)
    cost = float(idea.get("cost", 1) or 1)
    likelihood = float(idea.get("success_likelihood", 0.5) or 0.5)
    patch = float(idea.get("patch_surface", 1) or 1)
    # prefer high gain/likelihood, low cost/patch
    return (gain * likelihood) / max(cost * patch, 1e-6)

def rank(ideas: list[dict]) -> list[dict]:
    ranked = sorted(ideas, key=lambda i: (-score_idea(i), str(i.get("id",""))))
    out = []
    for idx, idea in enumerate(ranked, 1):
        row = dict(idea)
        row["score"] = round(score_idea(idea), 6)
        row["rank"] = idx
        out.append(row)
    return out

def evaluate(path: Path, expected_top: str | None = None) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    ideas = data.get("ideas") or []
    ranked = rank(ideas)
    top = ranked[0]["id"] if ranked else None
    reasons = []
    if expected_top and top != expected_top:
        reasons.append(f"top={top} expected={expected_top}")
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,
            "ranked": ranked, "top_id": top, "gate":"idea_rank_replay","version":1}

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--ideas-json", type=Path, required=True)
    ap.add_argument("--expect-top", default=None)
    args=ap.parse_args(argv)
    out=evaluate(args.ideas_json, args.expect_top)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
