#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# Package tree should PASS with --skip-dest
proc=subprocess.run([sys.executable,str(ROOT/"scripts"/"doctor.py"),"--root",str(ROOT),"--skip-dest"],capture_output=True,text=True)
payload=json.loads(proc.stdout or "{}")
reasons=[]
if payload.get("decision")!="PASS":
    reasons.append(f"doctor skip-dest expected PASS got {payload.get('decision')}")
# help text exists
help_proc=subprocess.run([sys.executable,str(ROOT/"scripts"/"doctor.py"),"--help"],capture_output=True,text=True)
if help_proc.returncode!=0 or "Health check" not in (help_proc.stdout+help_proc.stderr):
    reasons.append("doctor --help missing")
out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"payload":payload}
print(json.dumps(out, indent=2)); raise SystemExit(0 if out["decision"]=="PASS" else 1)
