#!/usr/bin/env python3
"""Offline end-to-end smoke for explore verify pipeline."""
from __future__ import annotations
import argparse, json, subprocess, sys
from pathlib import Path

STEPS = [
    ("campaign_schema", ["campaign_schema_validate.py"], True),  # special
    ("write_outputs_schema", ["write_outputs_schema.py", "--root"], False),
    ("artifact_completeness", ["artifact_completeness.py", "--root"], False),
    ("verify_phase", ["verify_phase.py", "--root"], False),
]

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--campaign", type=Path, default=None)
    args=ap.parse_args(argv)
    root=args.root.resolve(); scripts=Path(__file__).resolve().parent
    campaign = args.campaign or (root/"campaign.json")
    results=[]
    # schema
    proc=subprocess.run([sys.executable,str(scripts/"campaign_schema_validate.py"),"--campaign",str(campaign)],capture_output=True,text=True)
    try: payload=json.loads(proc.stdout or "{}")
    except json.JSONDecodeError: payload={"decision":"FAIL"}
    results.append({"step":"campaign_schema","decision":payload.get("decision","FAIL")})
    for name, argv_t, _ in [
        ("write_outputs_schema", ["write_outputs_schema.py","--root",str(root)], 0),
        ("artifact_completeness", ["artifact_completeness.py","--root",str(root)], 0),
        ("verify_phase", ["verify_phase.py","--root",str(root)], 0),
    ]:
        proc=subprocess.run([sys.executable,str(scripts/argv_t[0]),*argv_t[1:]],capture_output=True,text=True)
        try: payload=json.loads(proc.stdout or "{}")
        except json.JSONDecodeError: payload={"decision":"FAIL","stderr":proc.stderr}
        results.append({"step":name,"decision":payload.get("decision","FAIL")})
    fails=[r for r in results if r["decision"]!="PASS"]
    out={"decision":"PASS" if not fails else "FAIL","steps":results,"gate":"smoke_e2e","version":1}
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
