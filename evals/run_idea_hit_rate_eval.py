#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "idea_hit_rate.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        exp = root / "explore_outputs"
        exp.mkdir()
        (exp / "IDEA_RANK.json").write_text(json.dumps({
            "ideas": [{"id": "a"}, {"id": "b"}, {"id": "c"}]
        }))
        proc = subprocess.run([
            sys.executable, str(SCR), "--root", str(root),
            "--executed-id", "a", "--executed-id", "b", "--improved-id", "a",
        ], capture_output=True, text=True)
        payload = json.loads(proc.stdout or "{}")
        if abs(float(payload.get("hit_rate", -1)) - 0.5) > 1e-6:
            reasons.append(f"expected hit_rate 0.5 got {payload.get('hit_rate')}")
        if not (root / "metrics" / "idea_hit_rate.json").is_file():
            reasons.append("idea_hit_rate.json missing")
    if not (ROOT / "references" / "idea_hit_rate.md").is_file():
        reasons.append("missing docs")
    if "idea_hit_rate.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing idea_hit_rate")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
