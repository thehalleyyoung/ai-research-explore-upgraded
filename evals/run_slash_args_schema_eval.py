#!/usr/bin/env python3
from __future__ import annotations
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
fm=(ROOT/"SKILL.md").read_text(encoding="utf-8")
reasons=[]
if not fm.startswith("---"): reasons.append("SKILL.md missing frontmatter")
for needle in ["argument-hint", "ai-research-explore-upgraded", "freeze|explore|verify|resume|audit"]:
    if needle not in fm: reasons.append(f"frontmatter/SKILL missing {needle}")
ref=(ROOT/"references"/"slash_args_schema.md").read_text(encoding="utf-8")
for intent in ["freeze","explore","verify","resume","audit"]:
    if intent not in ref: reasons.append(f"schema missing intent {intent}")
ag=(ROOT/"agents"/"openai.yaml").read_text(encoding="utf-8")
if "argument_hint" not in ag: reasons.append("agents/openai.yaml missing argument_hint")
out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons}
print(json.dumps(out, indent=2)); raise SystemExit(0 if out["decision"]=="PASS" else 1)
