#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIX=ROOT/"evals"/"fixtures"/"source_lookup_mock"
SPEC=json.loads((FIX/"expected.json").read_text())
results=[]; ok_all=True
for case in SPEC["cases"]:
    cmd=[sys.executable,str(ROOT/"scripts"/"source_lookup_mock_test.py"),"--seed",str(FIX/case["seed"]),"--expect-count",str(case["expect_count"])]
    proc=subprocess.run(cmd,capture_output=True,text=True)
    payload=json.loads(proc.stdout or "{}"); got=payload.get("decision","FAIL")
    ok=got==case["expect"]; ok_all=ok_all and ok
    results.append({"id":case["id"],"expect":case["expect"],"got":got,"ok":ok})
print(json.dumps({"decision":"PASS" if ok_all else "FAIL","results":results},indent=2))
raise SystemExit(0 if ok_all else 1)
