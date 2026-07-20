#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "campaign_state_validate.py"

def run(state):
    return subprocess.run([sys.executable, str(SCR), "--state", str(state)],
                          capture_output=True, text=True)

def main():
    reasons = []
    schema = ROOT / "schemas" / "campaign_state.schema.json"
    if not schema.is_file():
        reasons.append("missing schema file")
    good = run(ROOT / "evals/fixtures/campaign_state/good.json")
    gp = json.loads(good.stdout or "{}")
    if gp.get("decision") != "PASS":
        reasons.append(f"good fixture expected PASS got {gp}")
    bad = run(ROOT / "evals/fixtures/campaign_state/bad_missing_phase.json")
    bp = json.loads(bad.stdout or "{}")
    if bp.get("decision") != "FAIL":
        reasons.append("bad fixture expected FAIL")
    if not (ROOT / "references" / "campaign_state_schema.md").is_file():
        reasons.append("missing docs")
    if "campaign_state_validate.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing campaign_state_validate")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
