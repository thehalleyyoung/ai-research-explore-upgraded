#!/usr/bin/env python3
"""Validate research_campaign / campaign.json freeze schema."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

REQUIRED = (
    "current_research", "task_family", "dataset", "benchmark",
    "evaluation_source", "sota_reference", "compute_budget",
)

def evaluate(path: Path) -> dict:
    reasons, checks = [], {}
    if not path.is_file():
        return {"decision":"FAIL","reasons":[f"missing {path}"],"gate":"campaign_schema_validate"}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return {"decision":"FAIL","reasons":[f"invalid JSON: {e}"],"gate":"campaign_schema_validate"}
    if not isinstance(data, dict):
        return {"decision":"FAIL","reasons":["campaign must be object"],"gate":"campaign_schema_validate"}
    for k in REQUIRED:
        v = data.get(k)
        ok = v is not None and str(v).strip() != ""
        checks[k] = "PASS" if ok else "FAIL"
        if not ok:
            reasons.append(f"missing/empty required field: {k}")
    # reject explicit novelty_proven true
    if data.get("novelty_proven") is True:
        reasons.append("novelty_proven=true is forbidden (hypothesis only)")
        checks["novelty_proven"] = "FAIL"
    else:
        checks["novelty_proven"] = "OK"
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"checks":checks,
            "path":str(path),"gate":"campaign_schema_validate","version":1}

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--campaign", type=Path, required=True)
    args=ap.parse_args(argv)
    out=evaluate(args.campaign)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
