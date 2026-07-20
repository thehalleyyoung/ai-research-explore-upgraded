#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CP = ROOT / "scripts" / "checkpoint.py"
RC = ROOT / "scripts" / "resume_campaign.py"

def main():
    reasons = []
    # no checkpoint -> FAIL
    with tempfile.TemporaryDirectory() as td:
        empty = Path(td)
        r = subprocess.run([sys.executable, str(RC), "--root", str(empty)],
                           capture_output=True, text=True)
        p = json.loads(r.stdout or "{}")
        if p.get("decision") != "FAIL":
            reasons.append("empty root should FAIL")
        # write ok checkpoint with existing artifact path
        art = empty / "explore_outputs"
        art.mkdir()
        subprocess.run([sys.executable, str(CP), "write", "--root", str(empty),
                        "--campaign-id", "c", "--phase", "explore", "--status", "ok",
                        "--artifact", f"explore_outputs={art}"], check=True, capture_output=True)
        r2 = subprocess.run([sys.executable, str(RC), "--root", str(empty)],
                            capture_output=True, text=True)
        p2 = json.loads(r2.stdout or "{}")
        if p2.get("decision") != "PASS":
            reasons.append(f"healthy resume expected PASS got {p2}")
        # missing artifact -> BLOCKED
        subprocess.run([sys.executable, str(CP), "write", "--root", str(empty),
                        "--campaign-id", "c", "--phase", "explore", "--status", "partial",
                        "--artifact", "explore_outputs=missing_dir"], check=True, capture_output=True)
        r3 = subprocess.run([sys.executable, str(RC), "--root", str(empty)],
                            capture_output=True, text=True)
        p3 = json.loads(r3.stdout or "{}")
        if p3.get("decision") != "BLOCKED":
            reasons.append(f"missing artifact expected BLOCKED got {p3.get('decision')}")
    if not (ROOT / "references" / "resume_campaign.md").is_file():
        reasons.append("missing resume_campaign.md")
    if "resume_campaign.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing resume_campaign")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
