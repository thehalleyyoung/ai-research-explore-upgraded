#!/usr/bin/env python3
"""Classify explore/resume failures into taxonomy codes."""
from __future__ import annotations
import argparse, json, re, sys

TAXONOMY = {
    "ANCHOR_MISSING": {"class": "precondition", "retryable": False, "patterns": [r"anchor", r"current_research", r"ANCHOR"]},
    "BASELINE_DRIFT": {"class": "freeze", "retryable": False, "patterns": [r"baseline.*drift", r"freeze.*mismatch"]},
    "SCHEMA_INVALID": {"class": "input", "retryable": True, "patterns": [r"schema", r"missing required", r"JSONDecodeError"]},
    "ARTIFACT_PARTIAL": {"class": "explore", "retryable": True, "patterns": [r"partial", r"incomplete artifact"]},
    "ARTIFACT_MISSING": {"class": "explore", "retryable": True, "patterns": [r"missing artifact", r"FileNotFoundError", r"No such file"]},
    "SMOKE_FAIL": {"class": "verify", "retryable": True, "patterns": [r"smoke", r"smoke_gate"]},
    "CLAIM_UNVERIFIED": {"class": "audit", "retryable": True, "patterns": [r"claim_ledger", r"unverified claim", r"scientific_claim"]},
    "FAIR_COMPARE": {"class": "compare", "retryable": True, "patterns": [r"fair.?comparison", r"comparability"]},
    "BUDGET_EXHAUSTED": {"class": "budget", "retryable": False, "patterns": [r"budget", r"max_runs", r"wall.?time"]},
    "HUMAN_BLOCKED": {"class": "checkpoint", "retryable": False, "patterns": [r"human.?checkpoint", r"waiting for user"]},
    "ORPHAN_RUN": {"class": "hygiene", "retryable": True, "patterns": [r"orphan"]},
}

def classify(message: str) -> dict:
    msg = message or ""
    for code, meta in TAXONOMY.items():
        for pat in meta["patterns"]:
            if re.search(pat, msg, re.I):
                return {
                    "decision": "PASS",
                    "failure": {
                        "code": code,
                        "taxonomy": meta["class"],
                        "retryable": meta["retryable"],
                        "message": msg[:2000],
                    },
                    "gate": "classify_failure",
                    "version": 1,
                }
    return {
        "decision": "PASS",
        "failure": {
            "code": "UNKNOWN",
            "taxonomy": "other",
            "retryable": False,
            "message": msg[:2000],
        },
        "gate": "classify_failure",
        "version": 1,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Classify failure messages into taxonomy codes")
    ap.add_argument("--message", required=True)
    ap.add_argument("--list", action="store_true", help="List taxonomy codes")
    args = ap.parse_args(argv)
    if args.list:
        print(json.dumps({"codes": list(TAXONOMY.keys()), "taxonomy": TAXONOMY}, indent=2))
        return 0
    out = classify(args.message)
    print(json.dumps(out, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
