#!/usr/bin/env python3
from __future__ import annotations
import json, py_compile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ORCH = ROOT / "scripts" / "orchestrate_explore.py"

def main():
    reasons = []
    if not ORCH.is_file():
        reasons.append("missing orchestrate_explore.py")
    else:
        try:
            py_compile.compile(str(ORCH), doraise=True)
        except Exception as e:
            reasons.append(f"compile fail: {e}")
        text = ORCH.read_text(encoding="utf-8")
        for needle in (
            "--resume", "--write-checkpoint", "--skip-idempotent-check",
            "maybe_resume_plan", "maybe_write_explore_checkpoint",
            "maybe_run_idempotent_reentry", "resume_plan", "idempotent_gate",
            "checkpoint_result",
        ):
            if needle not in text:
                reasons.append(f"orchestrate missing {needle}")
    ref = ROOT / "references" / "orchestrate_resume_wire.md"
    if not ref.is_file() or "--write-checkpoint" not in ref.read_text():
        reasons.append("missing orchestrate_resume_wire.md")
    skill = (ROOT / "SKILL.md").read_text()
    if "orchestrate_resume_wire" not in skill and "--write-checkpoint" not in skill:
        reasons.append("SKILL missing orchestrate resume wire docs")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
