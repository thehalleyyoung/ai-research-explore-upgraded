#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "post_install_smoke.py"

def main():
    reasons = []
    proc = subprocess.run([sys.executable, str(SCR), "--root", str(ROOT), "--skip-dest"],
                          capture_output=True, text=True)
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        payload = {}
        reasons.append("non-json smoke output")
    if payload.get("decision") != "PASS":
        reasons.append(f"skip-dest expected PASS got {payload.get('decision')} failed={payload.get('failed')}")
    help_p = subprocess.run([sys.executable, str(SCR), "--help"], capture_output=True, text=True)
    if "Post-install smoke" not in (help_p.stdout + help_p.stderr):
        reasons.append("help text missing")
    ref = ROOT / "references" / "post_install_smoke.md"
    if not ref.is_file() or "post_install_smoke" not in ref.read_text():
        reasons.append("missing post_install_smoke.md")
    if "post_install_smoke.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing post_install_smoke")
    if "post_install_smoke.py" not in (ROOT / "install.sh").read_text() and \
       "post_install_smoke" not in (ROOT / "README.md").read_text():
        reasons.append("README should mention post_install_smoke")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons, "payload": payload}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
