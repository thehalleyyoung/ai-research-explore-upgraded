#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    reasons = []
    ref = ROOT / "references" / "resume_procedure.md"
    if not ref.is_file():
        reasons.append("missing resume_procedure.md")
    else:
        text = ref.read_text(encoding="utf-8")
        for needle in ("resume_campaign.py", "checkpoint.py", "baseline_freeze_check",
                       "Anti-patterns", "verify_phase", "campaign_state_validate"):
            if needle not in text:
                reasons.append(f"resume_procedure.md missing {needle}")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if "## Resume Procedure" not in skill:
        reasons.append("SKILL missing Resume Procedure section")
    for needle in ("resume_campaign.py", "checkpoint.py", "resume_procedure.md"):
        if needle not in skill:
            reasons.append(f"SKILL missing {needle}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "resume_campaign.py" not in readme:
        reasons.append("README missing resume pointer")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
