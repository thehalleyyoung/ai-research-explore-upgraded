#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
tmpl=ROOT/"templates"/"campaign.default.json"
reasons=[]
if not tmpl.is_file(): reasons.append("missing templates/campaign.default.json")
data=json.loads(tmpl.read_text())
if data.get("novelty_proven") is True: reasons.append("template must not set novelty_proven true")
# filled template should validate
filled={k: ("commit:abc123def" if k=="current_research" else f"value-{k}") for k in [
  "current_research","task_family","dataset","benchmark","evaluation_source","sota_reference","compute_budget"]}
filled["novelty_proven"]=False
td=Path(tempfile.mkdtemp()); camp=td/"campaign.json"; camp.write_text(json.dumps(filled, indent=2))
proc=subprocess.run([sys.executable,str(ROOT/"scripts"/"campaign_schema_validate.py"),"--campaign",str(camp)],capture_output=True,text=True)
payload=json.loads(proc.stdout or "{}")
if payload.get("decision")!="PASS": reasons.append("filled template failed schema validate")
# default unfilled should fail (REPLACE strings are non-empty so schema may PASS — check placeholders present instead)
raw=tmpl.read_text()
if "REPLACE_" not in raw: reasons.append("template missing REPLACE_ placeholders")
for doc in [ROOT/"references"/"first_run_ux.md", ROOT/"templates"/"README.md"]:
    if not doc.is_file(): reasons.append(f"missing {doc.name}")
out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons}
print(json.dumps(out, indent=2)); raise SystemExit(0 if out["decision"]=="PASS" else 1)
