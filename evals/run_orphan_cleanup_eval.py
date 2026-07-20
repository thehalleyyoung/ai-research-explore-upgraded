#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CP = ROOT / "scripts" / "checkpoint.py"
OC = ROOT / "scripts" / "orphan_run_cleanup.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        kept = root / "explore_runs" / "run_kept"
        orphan = root / "explore_runs" / "run_orphan"
        kept.mkdir(parents=True)
        orphan.mkdir(parents=True)
        (kept / "ok.txt").write_text("k")
        (orphan / "x.txt").write_text("o")
        subprocess.run([sys.executable, str(CP), "write", "--root", str(root),
                        "--campaign-id", "c", "--phase", "explore", "--status", "ok",
                        "--artifact", f"run={kept}"], check=True, capture_output=True)
        scan = subprocess.run([sys.executable, str(OC), "--root", str(root), "--dry-run",
                               "--pattern", "explore_runs/*"], capture_output=True, text=True)
        sp = json.loads(scan.stdout or "{}")
        orphan_paths = {o["path"] for o in sp.get("orphans", [])}
        if str(orphan.resolve()) not in orphan_paths and str(orphan) not in orphan_paths:
            # compare resolved
            if not any(Path(p).name == "run_orphan" for p in orphan_paths):
                reasons.append(f"expected orphan run_orphan in {orphan_paths}")
        if any(Path(p).name == "run_kept" for p in orphan_paths):
            reasons.append("run_kept should not be orphan")
        apply = subprocess.run([sys.executable, str(OC), "--root", str(root), "--apply",
                                "--pattern", "explore_runs/*"], capture_output=True, text=True)
        ap = json.loads(apply.stdout or "{}")
        if orphan.exists():
            reasons.append("orphan should be removed after --apply")
        if not kept.exists():
            reasons.append("kept run should remain")
    if not (ROOT / "references" / "orphan_run_cleanup.md").is_file():
        reasons.append("missing docs")
    if "orphan_run_cleanup" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing orphan cleanup")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
