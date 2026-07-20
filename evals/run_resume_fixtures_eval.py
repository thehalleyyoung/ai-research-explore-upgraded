#!/usr/bin/env python3
"""With/without checkpoint fixtures for resume path."""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RC = ROOT / "scripts" / "resume_campaign.py"
WITH = ROOT / "evals" / "fixtures" / "resume" / "with_checkpoint"
WITHOUT = ROOT / "evals" / "fixtures" / "resume" / "without_checkpoint"

def main():
    reasons = []
    if not (WITH / ".explore_checkpoints" / "LATEST.json").is_file():
        reasons.append("with_checkpoint missing LATEST.json")
    w = subprocess.run([sys.executable, str(RC), "--root", str(WITH)], capture_output=True, text=True)
    wp = json.loads(w.stdout or "{}")
    if wp.get("decision") not in ("PASS", "BLOCKED"):
        reasons.append(f"with fixture expected PASS/BLOCKED got {wp.get('decision')}")
    # without -> FAIL
    wo = subprocess.run([sys.executable, str(RC), "--root", str(WITHOUT)], capture_output=True, text=True)
    wop = json.loads(wo.stdout or "{}")
    if wop.get("decision") != "FAIL":
        reasons.append(f"without fixture expected FAIL got {wop.get('decision')}")
    # docs mention with/without
    for rel in ("references/resume_fixtures.md",):
        if not (ROOT / rel).is_file():
            reasons.append(f"missing {rel}")
    skill = (ROOT / "SKILL.md").read_text()
    if "resume/with_checkpoint" not in skill and "resume fixtures" not in skill.lower():
        reasons.append("SKILL should mention resume fixtures")
    # COMPARISON pointer
    cmp = (ROOT / "COMPARISON.md").read_text()
    if "with_checkpoint" not in cmp:
        reasons.append("COMPARISON should mention resume fixtures")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons,
           "with": wp.get("decision"), "without": wop.get("decision")}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
