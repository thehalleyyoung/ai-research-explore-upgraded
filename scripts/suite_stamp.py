#!/usr/bin/env python3
"""Stamp eval harness results into suite_stamp.json + scorecard.json."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path

def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()[:16]

def build(root: Path, harness_payload: dict, out_dir: Path) -> dict:
    suites = []
    for rel in (harness_payload.get("results") or []):
        suite_path = root / (rel.get("suite") or "")
        suites.append({
            "suite": rel.get("suite"),
            "decision": rel.get("decision"),
            "seconds": rel.get("seconds"),
            "sha16": file_sha(suite_path) if suite_path.is_file() else None,
        })
    stamp = {
        "version": 1,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "harness_decision": harness_payload.get("decision"),
        "suites_run": harness_payload.get("suites_run", len(suites)),
        "suites_failed": harness_payload.get("suites_failed", sum(1 for s in suites if s["decision"]=="FAIL")),
        "suites": suites,
    }
    passed = sum(1 for s in suites if s["decision"]=="PASS")
    failed = sum(1 for s in suites if s["decision"]=="FAIL")
    skipped = sum(1 for s in suites if s["decision"]=="SKIP")
    scorecard = {
        "version": 2,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "total": len(suites),
        "pass_rate": round(passed / max(len(suites), 1), 4),
        "decision": "PASS" if failed == 0 and harness_payload.get("decision") == "PASS" else "FAIL",
        "stamp_path": str(out_dir / "suite_stamp.json"),
    }
    # Ship usefulness metrics into scorecard when available (T5).
    metrics_dir = root / "metrics"
    for name, key in (
        ("rollup.json", "metrics_rollup"),
        ("usefulness_scorecard.json", "usefulness_scorecard"),
        ("idea_hit_rate.json", "idea_hit_rate"),
        ("budget.json", "budget"),
        ("latency.json", "latency"),
    ):
        p = metrics_dir / name
        if p.is_file():
            try:
                scorecard[key] = json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                scorecard[key] = {"_error": "json_decode_failed", "path": str(p)}
    roll = scorecard.get("metrics_rollup") or {}
    usefulness = roll.get("usefulness") if isinstance(roll, dict) else None
    if isinstance(usefulness, dict) and usefulness.get("usefulness_score") is not None:
        scorecard["usefulness_score"] = usefulness.get("usefulness_score")
    usc = scorecard.get("usefulness_scorecard")
    if isinstance(usc, dict) and usc.get("overall") is not None:
        scorecard["usefulness_overall"] = usc.get("overall")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "suite_stamp.json").write_text(json.dumps(stamp, indent=2) + "\n", encoding="utf-8")
    (out_dir / "scorecard.json").write_text(json.dumps(scorecard, indent=2) + "\n", encoding="utf-8")
    return {"decision": scorecard["decision"], "scorecard": scorecard, "stamp": stamp}

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--harness-json", type=Path, default=None,
                    help="Use precomputed harness JSON instead of running full harness")
    ap.add_argument("--suite", action="append", default=None,
                    help="When running harness live, limit to these suites")
    ap.add_argument("--refresh-metrics", action="store_true",
                    help="Run metrics_rollup + usefulness_scorecard before stamping")
    args = ap.parse_args(argv)
    root = (args.root or Path(__file__).resolve().parents[1]).resolve()
    out_dir = args.out_dir or (root / "evals" / "review")
    if getattr(args, "refresh_metrics", False):
        for script in ("metrics_rollup.py", "usefulness_scorecard.py"):
            sp = root / "scripts" / script
            if sp.is_file():
                subprocess.run([sys.executable, str(sp), "--root", str(root)],
                               capture_output=True, text=True)
    if args.harness_json:
        harness_payload = json.loads(args.harness_json.read_text(encoding="utf-8"))
    else:
        cmd = [sys.executable, str(root / "evals" / "run_harness.py")]
        for s in args.suite or []:
            cmd.extend(["--suite", s])
        proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(root))
        try:
            harness_payload = json.loads(proc.stdout or "{}")
        except json.JSONDecodeError:
            harness_payload = {"decision": "FAIL", "raw": (proc.stdout or "")[-2000:], "results": []}
    out = build(root, harness_payload, out_dir)
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
