#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "checkpoint.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        w = subprocess.run([
            sys.executable, str(SCR), "write", "--root", str(root),
            "--campaign-id", "c1", "--phase", "explore", "--status", "partial",
            "--artifact", "out=explore_outputs", "--cursor-json", '{"i":1}',
        ], capture_output=True, text=True)
        wp = json.loads(w.stdout or "{}")
        if wp.get("decision") != "PASS":
            reasons.append(f"write fail {w.stderr}")
        rid = wp.get("checkpoint", {}).get("checkpoint_id")
        r = subprocess.run([sys.executable, str(SCR), "read", "--root", str(root)],
                           capture_output=True, text=True)
        rp = json.loads(r.stdout or "{}")
        if rp.get("checkpoint", {}).get("checkpoint_id") != rid:
            reasons.append("read latest mismatch")
        if not (root / "campaign_state.json").is_file():
            reasons.append("campaign_state.json not mirrored")
        lst = subprocess.run([sys.executable, str(SCR), "list", "--root", str(root)],
                             capture_output=True, text=True)
        lp = json.loads(lst.stdout or "{}")
        if lp.get("count", 0) < 1:
            reasons.append("list empty")
    if not (ROOT / "references" / "checkpoint.md").is_file():
        reasons.append("missing checkpoint.md")
    if "checkpoint.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing checkpoint")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
