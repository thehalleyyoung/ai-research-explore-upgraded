#!/usr/bin/env python3
"""Detect fair-comparison violations vs freeze snapshot."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

KEYS = ("metric", "split", "baseline", "dataset")

def evaluate(freeze: Path, candidate: Path) -> dict:
    reasons, violations = [], []
    if not freeze.is_file() or not candidate.is_file():
        return {"decision":"FAIL","reasons":["freeze or candidate JSON missing"],"gate":"fair_comparison"}
    fz = json.loads(freeze.read_text(encoding="utf-8"))
    cand = json.loads(candidate.read_text(encoding="utf-8"))
    for k in KEYS:
        fv, cv = fz.get(k), cand.get(k)
        if fv is None and cv is None:
            continue
        if fv != cv:
            violations.append({"field": k, "freeze": fv, "candidate": cv})
            reasons.append(f"violation: {k} freeze={fv!r} candidate={cv!r}")
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"violations":violations,
            "gate":"fair_comparison","version":1}

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--freeze", type=Path, required=True)
    ap.add_argument("--candidate", type=Path, required=True)
    args=ap.parse_args(argv)
    out=evaluate(args.freeze, args.candidate)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
