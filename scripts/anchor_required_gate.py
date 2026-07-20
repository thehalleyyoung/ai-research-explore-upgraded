#!/usr/bin/env python3
"""Fail-closed gate: durable current_research anchor must be present."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

HASH_RE = re.compile(r"^[0-9a-fA-F]{7,40}$")
PREFIXES = ("run:", "checkpoint:", "branch:", "commit:", "model:", "state:")

def valid_anchor(value: str) -> bool:
    v = (value or "").strip()
    if not v: return False
    if v.startswith(PREFIXES): return len(v.split(":",1)[1].strip()) > 0
    if HASH_RE.match(v): return True
    return len(v) >= 3  # allow path-like anchors

def evaluate(campaign: Path) -> dict:
    reasons, checks = [], {}
    if not campaign.is_file():
        return {"decision":"FAIL","reasons":["campaign missing"],"gate":"anchor_required"}
    try:
        data = json.loads(campaign.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return {"decision":"FAIL","reasons":[f"invalid JSON: {e}"],"gate":"anchor_required"}
    anchor = data.get("current_research")
    checks["present"] = "PASS" if anchor not in (None, "") else "FAIL"
    if not valid_anchor(str(anchor) if anchor is not None else ""):
        reasons.append("current_research missing/empty/invalid — fail-closed")
        checks["valid"] = "FAIL"
    else:
        checks["valid"] = "PASS"
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"checks":checks,
            "anchor": anchor, "gate":"anchor_required","version":1}

def main(argv=None)->int:
    ap=argparse.ArgumentParser(); ap.add_argument("--campaign", type=Path, required=True)
    args=ap.parse_args(argv)
    out=evaluate(args.campaign); print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
