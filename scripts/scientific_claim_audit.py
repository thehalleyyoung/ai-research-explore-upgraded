#!/usr/bin/env python3
"""Audit scientific prose for high-risk claim patterns and ledger coverage."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

PATTERNS = {
    "sota": re.compile(r"\b(sota|state[- ]of[- ]the[- ]art|beats? the leaderboard)\b", re.I),
    "causal": re.compile(r"\b(causes?|proves? that|due to|because of our method)\b", re.I),
    "global": re.compile(r"\b(always|never|guarantees?|universally)\b", re.I),
    "novelty": re.compile(r"\b(novel contribution|first method to|unprecedented)\b", re.I),
}

def scan_text(text: str) -> list[dict]:
    hits = []
    for name, rx in PATTERNS.items():
        for m in rx.finditer(text):
            hits.append({"pattern": name, "span": m.group(0), "start": m.start()})
    return hits

def load_ledger_ids(root: Path) -> set[str]:
    path = root / "explore_outputs" / "CLAIM_LEDGER.json"
    if not path.is_file():
        return set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return set()
    return {str(c.get("id")) for c in (data.get("claims") or []) if isinstance(c, dict)}

def evaluate(root: Path, files: list[Path], *, require_ledger_if_hits: bool = True) -> dict:
    reasons, checks, all_hits = [], {}, []
    for f in files:
        if not f.is_file():
            checks[str(f)] = "MISSING"
            continue
        text = f.read_text(encoding="utf-8")
        hits = scan_text(text)
        checks[str(f)] = f"{len(hits)}_hits"
        for h in hits:
            h = dict(h); h["file"] = str(f); all_hits.append(h)
    checks["hit_count"] = len(all_hits)
    ledger_ids = load_ledger_ids(root)
    checks["ledger_claim_count"] = len(ledger_ids)
    if all_hits and require_ledger_if_hits and not ledger_ids:
        reasons.append("high-risk claim language found but CLAIM_LEDGER.json missing/empty")
    if all_hits and require_ledger_if_hits:
        # soft: require at least as many ledger entries as distinct patterns
        patterns = {h["pattern"] for h in all_hits}
        if len(ledger_ids) < len(patterns):
            reasons.append(
                f"ledger has {len(ledger_ids)} claims but {len(patterns)} high-risk pattern types; expand ledger"
            )
    return {
        "decision": "PASS" if not reasons else "FAIL",
        "reasons": reasons,
        "checks": checks,
        "hits": all_hits,
        "gate": "scientific_claim_audit",
        "version": 1,
    }

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--file", action="append", default=None)
    ap.add_argument("--allow-without-ledger", action="store_true")
    args=ap.parse_args(argv)
    root=args.root.resolve()
    files = [Path(f) for f in args.file] if args.file else [
        root/"explore_outputs"/"SCIENTIFIC_CHANGELOG.md",
        root/"explore_outputs"/"SUMMARY.md",
    ]
    out=evaluate(root, files, require_ledger_if_hits=not args.allow_without_ledger)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
