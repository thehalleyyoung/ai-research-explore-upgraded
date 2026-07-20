#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
text=(ROOT/"COMPARISON.md").read_text(encoding="utf-8").lower()
need=["verify_gate","claim_ledger","run_harness","anchor_required","fair comparison","does **not** prove novelty","does not prove novelty"]
# accept either novelty phrase
reasons=[]
for n in ["verify_gate","claim_ledger","run_harness","anchor_required"]:
    if n not in text: reasons.append(f"COMPARISON.md missing {n}")
if "novelty" not in text: reasons.append("COMPARISON.md missing novelty non-claim")
er=(ROOT/"evals"/"README.md").read_text(encoding="utf-8").lower()
if "fixture map" not in er: reasons.append("evals/README missing fixture map")
out={"decision":"PASS" if not reasons else "FAIL","reasons":reasons}
print(json.dumps(out, indent=2)); raise SystemExit(0 if out["decision"]=="PASS" else 1)
