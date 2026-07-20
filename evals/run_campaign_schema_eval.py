#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts"/"campaign_schema_validate.py"
FIX=ROOT/"evals"/"fixtures"/"campaign_schema"
SPEC=json.loads((FIX/"expected.json").read_text())
def main()->int:
    results, ok_all=[], True
    for case in SPEC["cases"]:
        proc=subprocess.run([sys.executable,str(SCRIPT),"--campaign",str(FIX/case["path"])],capture_output=True,text=True)
        try: payload=json.loads(proc.stdout or "{}"); got=payload.get("decision","FAIL")
        except json.JSONDecodeError: got,payload="FAIL",{}
        ok=got==case["expect"]; ok_all=ok_all and ok
        results.append({"id":case["id"],"expect":case["expect"],"got":got,"ok":ok,"payload":payload})
    print(json.dumps({"decision":"PASS" if ok_all else "FAIL","results":results},indent=2)); return 0 if ok_all else 1
if __name__=="__main__": raise SystemExit(main())
