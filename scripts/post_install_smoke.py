#!/usr/bin/env python3
"""Post-install smoke: package tree + optional dual-dest checks without full harness."""
from __future__ import annotations
import argparse, json, py_compile, subprocess, sys
from pathlib import Path

CRITICAL = (
    "SKILL.md",
    "install.sh",
    "uninstall.sh",
    "scripts/doctor.py",
    "scripts/validate_args.py",
    "scripts/verify_gate.py",
    "scripts/verify_phase.py",
    "scripts/orchestrate_explore.py",
    "evals/run_harness.py",
)

def smoke_root(root: Path) -> list[dict]:
    findings = []
    for rel in CRITICAL:
        p = root / rel
        ok = p.is_file()
        item = {"check": f"exists:{rel}", "ok": ok, "path": str(p)}
        if ok and rel.endswith(".py"):
            try:
                py_compile.compile(str(p), doraise=True)
                item["compile"] = "PASS"
            except Exception as e:
                item["ok"] = False
                item["compile"] = f"FAIL:{e}"
        findings.append(item)
    # doctor --skip-dest
    doctor = root / "scripts" / "doctor.py"
    if doctor.is_file():
        proc = subprocess.run(
            [sys.executable, str(doctor), "--root", str(root), "--skip-dest"],
            capture_output=True, text=True,
        )
        try:
            payload = json.loads(proc.stdout or "{}")
            ok = payload.get("decision") == "PASS"
        except json.JSONDecodeError:
            ok = False
            payload = {"raw": (proc.stdout or "")[-500:]}
        findings.append({"check": "doctor_skip_dest", "ok": ok, "payload": payload})
    # validate_args schema
    va = root / "scripts" / "validate_args.py"
    if va.is_file():
        proc = subprocess.run([sys.executable, str(va), "--schema"], capture_output=True, text=True)
        ok = proc.returncode == 0 and "intents" in (proc.stdout or "")
        findings.append({"check": "validate_args_schema", "ok": ok})
    return findings

def smoke_dest(name: str) -> list[dict]:
    home = Path.home()
    out = []
    for label, base in (
        ("claude", home / ".claude" / "skills" / name),
        ("cursor", home / ".cursor" / "skills" / name),
    ):
        if not base.is_dir():
            out.append({
                "check": f"dest:{label}",
                "ok": False,
                "path": str(base),
                "message": f"Missing install destination: {base}. Run: bash install.sh {name}",
            })
            continue
        skill_ok = (base / "SKILL.md").is_file()
        verify_ok = (base / "scripts" / "verify_gate.py").is_file()
        ok = skill_ok and verify_ok
        msg = None if ok else f"Incomplete destination {base}: need SKILL.md + scripts/verify_gate.py"
        out.append({"check": f"dest:{label}", "ok": ok, "path": str(base), "message": msg})
    return out

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Post-install smoke for ai-research-explore-upgraded")
    ap.add_argument("--root", type=Path, default=None)
    ap.add_argument("--name", default="ai-research-explore-upgraded")
    ap.add_argument("--skip-dest", action="store_true")
    args = ap.parse_args(argv)
    root = (args.root or Path(__file__).resolve().parents[1]).resolve()
    findings = smoke_root(root)
    if not args.skip_dest:
        findings.extend(smoke_dest(args.name))
    failed = [f for f in findings if not f.get("ok")]
    out = {
        "decision": "PASS" if not failed else "FAIL",
        "gate": "post_install_smoke",
        "version": 1,
        "root": str(root),
        "failed": failed,
        "findings": findings,
        "hint": "On FAIL for dest:*, run bash install.sh then bash uninstall.sh if destinations are corrupt",
    }
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
