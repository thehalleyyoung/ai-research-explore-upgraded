#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "Capability matrix (all themes)",
    "Install UX (T3)",
    "Resume (T4)",
    "Metrics & usefulness (T5)",
    "With vs without",
    "Adopter entrypoints",
    "Honest non-claims",
    "verify_gate",
    "uninstall.sh",
    "resume_campaign.py",
    "metrics_rollup.py",
    "USEFULNESS.md",
    "DESTINATION_",
    "with_checkpoint",
    "with_metrics",
    "usefulness_scorecard.py",
    "suite_stamp.py",
]

def main():
    reasons = []
    text = (ROOT / "COMPARISON.md").read_text(encoding="utf-8")
    for needle in REQUIRED:
        if needle not in text:
            reasons.append(f"COMPARISON missing {needle}")
    # size sanity — comprehensive doc should be substantial
    if len(text) < 3500:
        reasons.append(f"COMPARISON too short ({len(text)} chars)")
    ref = ROOT / "references" / "comparison_comprehensive.md"
    if not ref.is_file():
        reasons.append("missing comparison_comprehensive.md")
    if "comparison_comprehensive" not in (ROOT / "SKILL.md").read_text() and "Capability matrix" not in (ROOT / "SKILL.md").read_text():
        # SKILL already points at COMPARISON; ensure still linked
        if "COMPARISON.md" not in (ROOT / "SKILL.md").read_text():
            reasons.append("SKILL missing COMPARISON pointer")
    readme = (ROOT / "README.md").read_text()
    if "COMPARISON.md" not in readme:
        reasons.append("README missing COMPARISON")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons, "chars": len(text)}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
