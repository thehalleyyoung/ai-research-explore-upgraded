#!/usr/bin/env python3
"""Meta-check: harness module lists expected suites and runs verify_gate."""
from __future__ import annotations
import importlib.util, json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIX=ROOT/"evals"/"fixtures"/"harness_smoke"
SPEC=json.loads((FIX/"expected.json").read_text())
def load_harness():
    path=ROOT/"evals"/"run_harness.py"
    spec=importlib.util.spec_from_file_location("run_harness", path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
def main()->int:
    mod=load_harness()
    suites=list(mod.DEFAULT_SUITES)
    reasons=[]
    if len(suites) < SPEC["min_suites"]:
        reasons.append(f"only {len(suites)} suites, need >= {SPEC['min_suites']}")
    for must in SPEC["must_include"]:
        if must not in suites: reasons.append(f"missing suite {must}")
    proc=subprocess.run([sys.executable,str(ROOT/"evals"/"run_harness.py"),"--suite","evals/run_verify_gate_eval.py"],capture_output=True,text=True,cwd=str(ROOT))
    try: payload=json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        payload={}; reasons.append("harness stdout not JSON")
    if payload.get("decision")!="PASS":
        reasons.append("verify_gate suite via harness not PASS")
    out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons,"suites":suites,"payload":payload}
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
