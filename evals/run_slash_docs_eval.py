#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
text=(ROOT/"README.md").read_text(encoding="utf-8")
reasons=[]
for needle in ["/ai-research-explore-upgraded freeze", "/ai-research-explore-upgraded verify",
              "/ai-research-explore-upgraded resume", "/ai-research-explore-upgraded audit",
              "bash install.sh"]:
    if needle not in text: reasons.append(f"README missing {needle}")
ref=(ROOT/"references"/"slash_invocation_examples.md").read_text(encoding="utf-8")
if "Slash Invocation" not in ref: reasons.append("missing slash reference")
out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons}
print(json.dumps(out, indent=2)); raise SystemExit(0 if out["decision"]=="PASS" else 1)
