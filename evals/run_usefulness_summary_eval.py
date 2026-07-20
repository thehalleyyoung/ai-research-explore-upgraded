#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    reasons = []
    path = ROOT / "USEFULNESS.md"
    if not path.is_file():
        reasons.append("missing USEFULNESS.md")
    else:
        text = path.read_text(encoding="utf-8")
        for needle in (
            "lllllllama/rigorpilot-skills@ai-research-explore",
            "T3 Install UX", "T4 Resume", "T5 Metrics",
            "metrics_rollup.py", "verify_phase.py", "Honest non-claims",
            "USEFULNESS_FORGE.md", "install.sh", "resume_campaign.py",
        ):
            if needle not in text:
                reasons.append(f"USEFULNESS.md missing {needle}")
    ref = ROOT / "references" / "usefulness_summary.md"
    if not ref.is_file():
        reasons.append("missing usefulness_summary.md")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "USEFULNESS.md" not in readme:
        reasons.append("README should link USEFULNESS.md")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if "USEFULNESS.md" not in skill:
        reasons.append("SKILL should link USEFULNESS.md")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
