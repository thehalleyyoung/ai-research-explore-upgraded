#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIX=ROOT/"evals"/"fixtures"/"idea_rank_replay"
SPEC=json.loads((FIX/"expected.json").read_text())
results=[]
# positive
proc=subprocess.run([sys.executable,str(ROOT/"scripts"/"idea_rank_replay.py"),
  "--ideas-json",str(FIX/"ideas.json"),"--expect-top",SPEC["expect_top"]],capture_output=True,text=True)
payload=json.loads(proc.stdout or "{}")
results.append({"id":"correct_top","expect":"PASS","got":payload.get("decision"),"ok":payload.get("decision")=="PASS","payload":payload})
# negative expect
proc2=subprocess.run([sys.executable,str(ROOT/"scripts"/"idea_rank_replay.py"),
  "--ideas-json",str(FIX/"ideas.json"),"--expect-top","low"],capture_output=True,text=True)
payload2=json.loads(proc2.stdout or "{}")
results.append({"id":"wrong_expect","expect":"FAIL","got":payload2.get("decision"),"ok":payload2.get("decision")=="FAIL","payload":payload2})
ok_all=all(r["ok"] for r in results)
print(json.dumps({"decision":"PASS" if ok_all else "FAIL","results":results},indent=2))
raise SystemExit(0 if ok_all else 1)
