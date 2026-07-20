#!/usr/bin/env python3
"""Comparability substance checker for explore_outputs/COMPARABILITY_REPORT.md."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

REQUIRED_TOKENS = ("baseline", "metric", "split")
PROTOCOL_TOKENS = ("protocol", "seed", "hyperparameter", "checkpoint", "budget")
INCOMPARABILITY_MARKERS = ("incomparable", "not comparable", "apples-to-oranges", "different split", "different metric")

def evaluate(report: Path, *, require_protocol: bool = False) -> dict:
    reasons = []
    checks = {}
    if not report.is_file():
        return {"decision": "FAIL", "reasons": ["COMPARABILITY_REPORT.md missing"], "checks": {"exists": "FAIL"}}
    text = report.read_text(encoding="utf-8")
    low = text.lower()
    checks["exists"] = "PASS"
    if len(text.strip()) < 80:
        reasons.append("report too short (<80 chars)")
        checks["length"] = "FAIL"
    else:
        checks["length"] = "PASS"
    missing = [t for t in REQUIRED_TOKENS if t not in low]
    checks["required_tokens"] = "PASS" if not missing else "FAIL"
    if missing:
        reasons.append("missing required tokens: " + ", ".join(missing))
    proto_hits = [t for t in PROTOCOL_TOKENS if t in low]
    if require_protocol and not proto_hits:
        checks["protocol"] = "FAIL"
        reasons.append("require_protocol: need one of " + ", ".join(PROTOCOL_TOKENS))
    else:
        checks["protocol"] = "PASS" if proto_hits else "SKIP"
    incomp = [m for m in INCOMPARABILITY_MARKERS if m in low]
    checks["incomparability_disclosed"] = "YES" if incomp else "NO"
    # Fair comparison heuristic: if metric delta claimed without baseline token already caught
    claims_lift = bool(re.search(r"\b(improves?|beats?|outperforms?|lift|gain|sota)\b", low))
    checks["lift_language"] = "YES" if claims_lift else "NO"
    if claims_lift and missing:
        reasons.append("lift/SOTA language present while required comparability tokens missing")
    return {
        "decision": "PASS" if not reasons else "FAIL",
        "reasons": reasons,
        "checks": checks,
        "path": str(report),
        "gate": "comparability_check",
        "version": 1,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--report", type=Path, default=None)
    ap.add_argument("--require-protocol", action="store_true")
    args = ap.parse_args(argv)
    report = args.report or (args.root.resolve() / "explore_outputs" / "COMPARABILITY_REPORT.md")
    out = evaluate(report, require_protocol=args.require_protocol)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
