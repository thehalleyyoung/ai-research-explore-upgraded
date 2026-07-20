#!/usr/bin/env python3
from __future__ import annotations
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
text=(ROOT/"install.sh").read_text(encoding="utf-8")
reasons=[]
for needle in ["install_skill_dual.sh", "REQUIRED_REL", "verify_dest", "CLAUDE_DEST", "CURSOR_DEST", "install_receipt.json"]:
    if needle not in text: reasons.append(f"install.sh missing {needle}")
for rel in ["SKILL.md", "scripts/verify_gate.py", "evals/run_harness.py"]:
    if rel not in text: reasons.append(f"install.sh does not require {rel}")
ref=(ROOT/"references"/"dual_install_verify.md").read_text(encoding="utf-8")
if "Dual-Install" not in ref: reasons.append("missing dual_install_verify.md substance")
out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons}
print(json.dumps(out, indent=2)); raise SystemExit(0 if out["decision"]=="PASS" else 1)
