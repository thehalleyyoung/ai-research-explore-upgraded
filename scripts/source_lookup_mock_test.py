#!/usr/bin/env python3
"""Offline mock source-lookup inventory shape test."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

REQUIRED_KEYS = ("source_id", "locator", "title", "status")

def mock_lookup(seed: dict) -> list[dict]:
    """Deterministic mock: expand seed locators into inventory records."""
    out = []
    for i, loc in enumerate(seed.get("locators") or []):
        out.append({
            "source_id": f"src-{i}",
            "locator": loc,
            "title": f"Mock title for {loc}",
            "status": "resolved" if loc else "unresolved",
            "provider": "mock",
        })
    return out

def evaluate(seed_path: Path, expect_count: int | None = None) -> dict:
    seed = json.loads(seed_path.read_text(encoding="utf-8"))
    inv = mock_lookup(seed)
    reasons = []
    for rec in inv:
        missing = [k for k in REQUIRED_KEYS if k not in rec or rec[k] in (None, "")]
        if missing:
            reasons.append(f"{rec.get('source_id')}: missing {missing}")
    if expect_count is not None and len(inv) != expect_count:
        reasons.append(f"count={len(inv)} expected={expect_count}")
    if seed.get("locators") and not inv:
        reasons.append("non-empty locators produced empty inventory")
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"inventory":inv,
            "gate":"source_lookup_mock","version":1}

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--seed", type=Path, required=True)
    ap.add_argument("--expect-count", type=int, default=None)
    args=ap.parse_args(argv)
    out=evaluate(args.seed, args.expect_count)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
