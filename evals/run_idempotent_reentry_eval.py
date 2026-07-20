#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CP = ROOT / "scripts" / "checkpoint.py"
ID = ROOT / "scripts" / "idempotent_reentry.py"

def run(root, phase, force=False):
    cmd = [sys.executable, str(ID), "--root", str(root), "--phase", phase]
    if force:
        cmd.append("--force")
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        # no checkpoint -> PASS
        r0 = run(root, "freeze")
        p0 = json.loads(r0.stdout or "{}")
        if p0.get("decision") != "PASS" or r0.returncode != 0:
            reasons.append("empty should PASS")
        subprocess.run([sys.executable, str(CP), "write", "--root", str(root),
                        "--campaign-id", "c", "--phase", "explore", "--status", "ok"],
                       check=True, capture_output=True)
        r1 = run(root, "explore")
        p1 = json.loads(r1.stdout or "{}")
        if p1.get("decision") != "SKIP" or r1.returncode != 3:
            reasons.append(f"ok explore reentry should SKIP got {p1} rc={r1.returncode}")
        r2 = run(root, "freeze")
        p2 = json.loads(r2.stdout or "{}")
        if p2.get("decision") != "REFUSE" or r2.returncode != 4:
            reasons.append(f"regression should REFUSE got {p2}")
        r3 = run(root, "explore", force=True)
        p3 = json.loads(r3.stdout or "{}")
        if p3.get("decision") != "PASS":
            reasons.append("force should PASS")
    if not (ROOT / "references" / "idempotent_reentry.md").is_file():
        reasons.append("missing docs")
    if "idempotent_reentry" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing idempotent_reentry")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
