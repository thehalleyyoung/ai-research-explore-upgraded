#!/usr/bin/env python3
"""Gate literature contrast packaging before novelty-adjacent claims."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

REQUIRED_SECTIONS = ("seeds", "overlap", "delta", "limits")
NOVELTY_LANG = re.compile(r"\b(novel|novelty|first to|unprecedented|sota claim)\b", re.I)
DISCLAIMER = re.compile(r"\b(not (a )?novelty proof|hypothesis only|unverified novelty|no novelty claim)\b", re.I)

def evaluate(path: Path, *, require_disclaimer_if_novelty_lang: bool = True) -> dict:
    reasons, checks = [], {}
    if not path.is_file():
        return {"decision":"FAIL","reasons":["LITERATURE_CONTRAST.md missing"],"checks":{"exists":"FAIL"},"gate":"literature_contrast_gate"}
    text = path.read_text(encoding="utf-8"); low = text.lower()
    checks["exists"] = "PASS"
    if len(text.strip()) < 120:
        reasons.append("contrast artifact too short (<120 chars)"); checks["length"]="FAIL"
    else:
        checks["length"]="PASS"
    missing = [s for s in REQUIRED_SECTIONS if s not in low]
    checks["sections"] = "PASS" if not missing else "FAIL"
    if missing: reasons.append("missing section tokens: "+", ".join(missing))
    # citation-ish markers
    cite_hits = len(re.findall(r"(arxiv:|doi:|http://|https://|\[[0-9]+\])", text, re.I))
    checks["citations"] = "PASS" if cite_hits >= 1 else "FAIL"
    if cite_hits < 1: reasons.append("need at least one citation marker (arxiv:/doi:/url/[n])")
    novelty = bool(NOVELTY_LANG.search(text))
    checks["novelty_language"] = "YES" if novelty else "NO"
    has_disc = bool(DISCLAIMER.search(text))
    checks["non_novelty_disclaimer"] = "YES" if has_disc else "NO"
    if require_disclaimer_if_novelty_lang and novelty and not has_disc:
        reasons.append("novelty-adjacent language without non-novelty disclaimer")
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"checks":checks,
            "path":str(path),"gate":"literature_contrast_gate","version":1}

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--report", type=Path, default=None)
    args=ap.parse_args(argv)
    report=args.report or (args.root.resolve()/"explore_outputs"/"LITERATURE_CONTRAST.md")
    out=evaluate(report)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
