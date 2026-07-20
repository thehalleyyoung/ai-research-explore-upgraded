#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CP = ROOT / "scripts" / "checkpoint.py"
RC = ROOT / "scripts" / "recover_artifacts.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        out = root / "explore_outputs"
        out.mkdir()
        (out / "a.txt").write_text("x")
        subprocess.run([sys.executable, str(CP), "write", "--root", str(root),
                        "--campaign-id", "c", "--phase", "explore", "--status", "partial",
                        "--artifact", f"explore_outputs={out}"], check=True, capture_output=True)
        # backup
        b = subprocess.run([sys.executable, str(RC), "backup", "--root", str(root),
                            "--key", "explore_outputs", "--path", str(out)],
                           capture_output=True, text=True)
        bp = json.loads(b.stdout or "{}")
        if not bp.get("ok"):
            reasons.append(f"backup failed {bp}")
        # destroy and restore
        import shutil
        shutil.rmtree(out)
        r = subprocess.run([sys.executable, str(RC), "restore", "--root", str(root),
                            "--key", "explore_outputs", "--path", "explore_outputs",
                            "--write-checkpoint", "--campaign-id", "c"],
                           capture_output=True, text=True)
        rp = json.loads(r.stdout or "{}")
        if rp.get("decision") != "PASS" or not (root / "explore_outputs" / "a.txt").is_file():
            reasons.append(f"restore failed {rp}")
        inv = subprocess.run([sys.executable, str(RC), "inventory", "--root", str(root)],
                             capture_output=True, text=True)
        ip = json.loads(inv.stdout or "{}")
        if ip.get("decision") not in ("PASS", "PARTIAL"):
            reasons.append(f"inventory bad {ip}")
    if not (ROOT / "references" / "partial_artifact_recovery.md").is_file():
        reasons.append("missing docs")
    if "recover_artifacts.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing recover_artifacts")
    outj = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(outj, indent=2))
    return 0 if outj["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
