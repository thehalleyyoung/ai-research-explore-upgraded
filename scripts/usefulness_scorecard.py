#!/usr/bin/env python3
"""Build a human+machine usefulness scorecard from metrics rollup (+ optional inputs)."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
import subprocess, sys

DIMENSIONS = (
    ("verification", "Eval / verify gate pass rate"),
    ("resumability", "Checkpoint / resume tooling present"),
    ("install_ux", "Dual-install + doctor + smoke present"),
    ("measurability", "Metrics rollup + budgets/hit-rate/latency"),
    ("honesty", "COMPARISON non-claims + fair-comparison gates"),
)

def dim_scores(root: Path, rollup: dict) -> list[dict]:
    u = rollup.get("usefulness") or {}
    scripts = root / "scripts"
    refs = root / "references"
    scores = []
    # verification
    pr = u.get("pass_rate")
    v = 0.0 if pr is None else min(1.0, float(pr))
    scores.append({"id": "verification", "score": round(v, 3), "detail": f"pass_rate={pr}"})
    # resumability
    resume_files = [
        scripts / "checkpoint.py", scripts / "resume_campaign.py",
        scripts / "idempotent_reentry.py", refs / "resume_procedure.md",
    ]
    r = sum(1 for p in resume_files if p.is_file()) / len(resume_files)
    scores.append({"id": "resumability", "score": round(r, 3), "detail": f"{int(r*len(resume_files))}/{len(resume_files)} files"})
    # install_ux
    install_files = [
        root / "install.sh", root / "uninstall.sh", scripts / "doctor.py",
        scripts / "post_install_smoke.py", scripts / "validate_args.py",
    ]
    i = sum(1 for p in install_files if p.is_file()) / len(install_files)
    scores.append({"id": "install_ux", "score": round(i, 3), "detail": f"{int(i*len(install_files))}/{len(install_files)} files"})
    # measurability
    m_parts = [
        u.get("has_budget"), u.get("has_hit_rate"), u.get("has_latency"),
        (scripts / "metrics_rollup.py").is_file(),
    ]
    m = sum(1 for x in m_parts if x) / len(m_parts)
    scores.append({"id": "measurability", "score": round(m, 3), "detail": f"signals={sum(1 for x in m_parts if x)}/{len(m_parts)}"})
    # honesty
    cmp = (root / "COMPARISON.md").read_text(encoding="utf-8") if (root / "COMPARISON.md").is_file() else ""
    honesty = 0.0
    if "Honest non-claims" in cmp or "does **not** prove" in cmp or "does not prove" in cmp.lower():
        honesty += 0.5
    if (scripts / "fair_comparison_violations.py").is_file():
        honesty += 0.3
    if (scripts / "claim_ledger.py").is_file():
        honesty += 0.2
    scores.append({"id": "honesty", "score": round(min(honesty, 1.0), 3), "detail": "comparison+gates"})
    return scores

def build(root: Path, rollup: dict) -> dict:
    dims = dim_scores(root, rollup)
    overall = round(sum(d["score"] for d in dims) / max(len(dims), 1), 4)
    decision = "PASS" if overall >= 0.6 and (rollup.get("usefulness") or {}).get("suites_failed", 0) == 0 else "FAIL"
    return {
        "version": 1,
        "gate": "usefulness_scorecard",
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "overall": overall,
        "decision": decision,
        "dimensions": dims,
        "rollup_usefulness_score": (rollup.get("usefulness") or {}).get("usefulness_score"),
        "threshold": 0.6,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Usefulness scorecard")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--rollup-json", type=Path, default=None)
    ap.add_argument("--run-rollup", action="store_true", help="Run metrics_rollup first")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    if args.run_rollup:
        subprocess.run([sys.executable, str(root / "scripts" / "metrics_rollup.py"), "--root", str(root)],
                       check=False, capture_output=True)
    rollup_path = args.rollup_json or (root / "metrics" / "rollup.json")
    if rollup_path.is_file():
        rollup = json.loads(rollup_path.read_text(encoding="utf-8"))
    else:
        # synthesize minimal rollup via import path
        sys.path.insert(0, str(root / "scripts"))
        from metrics_rollup import rollup as do_rollup  # type: ignore
        rollup = do_rollup(root)
    card = build(root, rollup)
    out = args.out or (root / "metrics" / "usefulness_scorecard.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(card, indent=2) + "\n", encoding="utf-8")
    card["out"] = str(out)
    print(json.dumps(card, indent=2))
    return 0 if card["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
