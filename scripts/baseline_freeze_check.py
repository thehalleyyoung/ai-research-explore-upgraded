#!/usr/bin/env python3
"""Verify live campaign fields still match a frozen baseline snapshot."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from typing import Any

FREEZE_FIELDS = (
    "current_research", "task_family", "dataset", "benchmark",
    "evaluation_source", "sota_reference", "compute_budget",
)

def _canonical(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))

def fingerprint(campaign: dict) -> dict:
    subset = {k: campaign.get(k) for k in FREEZE_FIELDS}
    blob = _canonical(subset)
    return {"fields": subset, "sha256": hashlib.sha256(blob.encode()).hexdigest(), "canonical": blob}

def load_json(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"not an object: {path}")
    return data

def evaluate(live: Path, freeze: Path) -> dict:
    reasons, checks = [], {}
    if not live.is_file():
        return {"decision":"FAIL","reasons":[f"live campaign missing: {live}"],"gate":"baseline_freeze_check"}
    if not freeze.is_file():
        return {"decision":"FAIL","reasons":[f"freeze snapshot missing: {freeze}"],"gate":"baseline_freeze_check"}
    live_c, freeze_c = load_json(live), load_json(freeze)
    live_fp, freeze_fp = fingerprint(live_c), fingerprint(freeze_c)
    checks["live_sha"] = live_fp["sha256"]; checks["freeze_sha"] = freeze_fp["sha256"]
    if live_fp["sha256"] != freeze_fp["sha256"]:
        drift = []
        for k in FREEZE_FIELDS:
            if live_fp["fields"].get(k) != freeze_fp["fields"].get(k):
                drift.append(k)
        reasons.append("freeze drift in fields: " + (", ".join(drift) if drift else "(canonical mismatch)"))
        checks["drift"] = drift
    else:
        checks["drift"] = []
    # require non-empty current_research
    if not live_c.get("current_research"):
        reasons.append("current_research empty on live campaign")
        checks["current_research"] = "FAIL"
    else:
        checks["current_research"] = "PASS"
    return {"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"checks":checks,
            "live":str(live),"freeze":str(freeze),"gate":"baseline_freeze_check","version":1}

def cmd_write_freeze(live: Path, out: Path) -> dict:
    live_c = load_json(live)
    fp = fingerprint(live_c)
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version":1, "freeze": fp["fields"], "sha256": fp["sha256"]}
    # store as campaign-shaped for compare, plus metadata
    snap = dict(fp["fields"])
    snap["_freeze_meta"] = {"sha256": fp["sha256"]}
    out.write_text(json.dumps(snap, indent=2)+"\n", encoding="utf-8")
    return {"decision":"PASS","action":"write_freeze","path":str(out),"sha256":fp["sha256"]}

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    sub=ap.add_subparsers(dest="cmd", required=True)
    p_check=sub.add_parser("check")
    p_check.add_argument("--live", type=Path, default=None)
    p_check.add_argument("--freeze", type=Path, default=None)
    p_write=sub.add_parser("write-freeze")
    p_write.add_argument("--live", type=Path, default=None)
    p_write.add_argument("--out", type=Path, default=None)
    args=ap.parse_args(argv)
    root=args.root.resolve()
    if args.cmd=="write-freeze":
        live=args.live or (root/"campaign.json")
        out=args.out or (root/"explore_outputs"/"BASELINE_FREEZE.json")
        result=cmd_write_freeze(live, out)
    else:
        live=args.live or (root/"campaign.json")
        freeze=args.freeze or (root/"explore_outputs"/"BASELINE_FREEZE.json")
        result=evaluate(live, freeze)
    print(json.dumps(result, indent=2)); return 0 if result.get("decision")=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
