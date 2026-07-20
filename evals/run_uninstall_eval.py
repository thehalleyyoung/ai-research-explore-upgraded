#!/usr/bin/env python3
"""Eval: uninstall.sh exists, is executable-documented, and --help/--dry-run behave."""
from __future__ import annotations
import json, os, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UNINSTALL = ROOT / "uninstall.sh"
REF = ROOT / "references" / "uninstall_reinstall.md"

def main() -> int:
    reasons = []
    if not UNINSTALL.is_file():
        reasons.append("missing uninstall.sh")
    else:
        text = UNINSTALL.read_text(encoding="utf-8")
        for needle in ("--dry-run", "--force", "looks_like_skill", "reinstall:"):
            if needle not in text:
                reasons.append(f"uninstall.sh missing {needle}")
        help_p = subprocess.run(["bash", str(UNINSTALL), "--help"], capture_output=True, text=True)
        blob = help_p.stdout + help_p.stderr
        if help_p.returncode != 0 or "uninstall.sh" not in blob:
            reasons.append("uninstall --help failed")
        # dry-run against a fake name that does not exist should succeed
        dry = subprocess.run(
            ["bash", str(UNINSTALL), "skillremix-uninstall-eval-missing", "--dry-run"],
            capture_output=True, text=True,
        )
        if dry.returncode != 0:
            reasons.append(f"dry-run missing dest failed: {dry.stderr[-400:]}")
        if "skip (missing)" not in (dry.stdout + dry.stderr):
            reasons.append("dry-run should skip missing destinations")
    if not REF.is_file():
        reasons.append("missing references/uninstall_reinstall.md")
    else:
        rtxt = REF.read_text(encoding="utf-8")
        for needle in ("uninstall.sh", "reinstall", "doctor", "--force"):
            if needle not in rtxt:
                reasons.append(f"uninstall_reinstall.md missing {needle}")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if "uninstall.sh" not in skill:
        reasons.append("SKILL.md does not document uninstall.sh")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "uninstall.sh" not in readme:
        reasons.append("README.md does not document uninstall.sh")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons, "gate": "uninstall_reinstall"}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
