#!/usr/bin/env python3
"""Install/health doctor for ai-research-explore-upgraded (read-only)."""
from __future__ import annotations
import argparse, json, os, py_compile, sys
from pathlib import Path

REQUIRED_SCRIPTS = (
    "scripts/verify_gate.py",
    "scripts/verify_phase.py",
    "scripts/claim_ledger.py",
    "scripts/pre_done_status.py",
    "scripts/campaign_schema_validate.py",
    "evals/run_harness.py",
    "install.sh",
)

def check_tree(root: Path) -> list[dict]:
    findings = []
    skill = root / "SKILL.md"
    findings.append({"check": "SKILL.md", "ok": skill.is_file(), "path": str(skill)})
    for rel in REQUIRED_SCRIPTS:
        p = root / rel
        ok = p.is_file()
        item = {"check": rel, "ok": ok, "path": str(p)}
        if ok and rel.endswith(".py"):
            try:
                py_compile.compile(str(p), doraise=True)
                item["compile"] = "PASS"
            except Exception as e:
                item["ok"] = False
                item["compile"] = f"FAIL: {e}"
        findings.append(item)
    return findings

def check_dest(name: str) -> list[dict]:
    home = Path.home()
    out = []
    for label, base in (("claude", home/".claude"/"skills"/name), ("cursor", home/".cursor"/"skills"/name)):
        exists = base.is_dir()
        skill_ok = (base/"SKILL.md").is_file() if exists else False
        out.append({"check": f"dest:{label}", "ok": exists and skill_ok, "path": str(base), "exists": exists, "skill": skill_ok})
    return out

def main(argv=None)->int:
    ap=argparse.ArgumentParser(description="Health check for ai-research-explore-upgraded")
    ap.add_argument("--root", type=Path, default=None, help="Package root (default: parent of scripts/)")
    ap.add_argument("--name", default="ai-research-explore-upgraded")
    ap.add_argument("--skip-dest", action="store_true", help="Do not check ~/.claude and ~/.cursor installs")
    args=ap.parse_args(argv)
    root = (args.root or Path(__file__).resolve().parents[1]).resolve()
    findings = check_tree(root)
    if not args.skip_dest:
        findings.extend(check_dest(args.name))
    failed = [f for f in findings if not f.get("ok")]
    out = {
        "decision": "PASS" if not failed else "FAIL",
        "root": str(root),
        "failed": failed,
        "findings": findings,
        "gate": "doctor",
        "version": 1,
    }
    print(json.dumps(out, indent=2))
    return 0 if out["decision"]=="PASS" else 1

if __name__=="__main__":
    raise SystemExit(main())
