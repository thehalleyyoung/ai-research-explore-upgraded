#!/usr/bin/env python3
from __future__ import annotations
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    reasons = []
    ypath = ROOT / "agents" / "openai.yaml"
    if not ypath.is_file():
        reasons.append("missing agents/openai.yaml")
        print(json.dumps({"decision": "FAIL", "reasons": reasons}))
        return 1
    text = ypath.read_text(encoding="utf-8")
    for needle in (
        "argument_hint:", "invocation_examples:", "install:",
        "doctor:", "smoke:", "validate_args:", "uninstall:",
        "freeze|explore|verify|resume|audit",
    ):
        if needle not in text:
            reasons.append(f"openai.yaml missing {needle}")
    # icons exist if referenced
    for rel in ("agents/assets/icon-small.svg", "agents/assets/icon-large.svg"):
        if not (ROOT / rel).is_file():
            reasons.append(f"missing {rel}")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r"^argument-hint:\s*\"([^\"]+)\"", skill, re.M)
    if m:
        hint = m.group(1)
        if hint not in text:
            reasons.append("argument_hint drift vs SKILL.md frontmatter")
    ref = ROOT / "references" / "agent_yaml_polish.md"
    if not ref.is_file():
        reasons.append("missing agent_yaml_polish.md")
    if "agent_yaml_polish" not in skill and "Agent YAML" not in skill:
        reasons.append("SKILL should document agent yaml polish")
    # T3 closeout: COMPARISON install section still present
    if "## Install UX (T3)" not in (ROOT / "COMPARISON.md").read_text(encoding="utf-8"):
        reasons.append("COMPARISON Install UX missing at T3 closeout")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
