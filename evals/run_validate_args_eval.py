#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "validate_args.py"

def run(argv):
    return subprocess.run([sys.executable, str(SCR), *argv], capture_output=True, text=True)

def main():
    reasons = []
    empty = run([])
    try:
        ep = json.loads(empty.stdout or "{}")
    except json.JSONDecodeError:
        ep = {}
        reasons.append("empty args non-json")
    if ep.get("decision") != "FAIL":
        reasons.append("empty should FAIL")
    good = run(["freeze", "current_research=commit:x", "task_family=t", "dataset=d"])
    gp = json.loads(good.stdout or "{}")
    if gp.get("decision") != "PASS" or gp.get("intent") != "freeze":
        reasons.append(f"good freeze expected PASS got {gp}")
    thin = run(["freeze"])
    tp = json.loads(thin.stdout or "{}")
    if tp.get("decision") != "FAIL":
        reasons.append("thin freeze should FAIL")
    schema = run(["--schema"])
    if schema.returncode != 0 or "intents" not in (schema.stdout or ""):
        reasons.append("schema failed")
    ref = ROOT / "references" / "validate_args.md"
    if not ref.is_file() or "validate_args" not in ref.read_text():
        reasons.append("missing validate_args.md")
    skill = (ROOT / "SKILL.md").read_text()
    if "validate_args.py" not in skill:
        reasons.append("SKILL missing validate_args")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
