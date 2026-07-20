#!/usr/bin/env python3
"""Unified eval harness for ai-research-explore-upgraded."""
from __future__ import annotations
import argparse, json, subprocess, sys, time
from pathlib import Path

# Known suite runners relative to package root
DEFAULT_SUITES = [
    "evals/run_verify_gate_eval.py",
    "evals/run_claim_ledger_eval.py",
    "evals/run_comparability_check_eval.py",
    "evals/run_smoke_gate_eval.py",
    "evals/run_literature_contrast_eval.py",
    "evals/run_baseline_freeze_eval.py",
    "evals/run_artifact_completeness_eval.py",
    "evals/run_scientific_claim_audit_eval.py",
    "evals/run_pre_done_status_eval.py",
    "evals/run_verify_phase_eval.py",
    "evals/run_campaign_schema_eval.py",
    "evals/run_harness_meta_eval.py",
    "evals/run_idea_rank_replay_eval.py",
    "evals/run_source_lookup_mock_eval.py",
    "evals/run_write_outputs_schema_eval.py",
    "evals/run_smoke_e2e_eval.py",
    "evals/run_suite_stamp_eval.py",
    "evals/run_anchor_required_eval.py",
    "evals/run_fair_comparison_eval.py",
    "evals/run_comparison_docs_eval.py",
    "evals/run_uninstall_eval.py",
    "evals/run_validate_args_eval.py",
    "evals/run_post_install_smoke_eval.py",
    "evals/run_comparison_install_eval.py",
    "evals/run_agent_yaml_eval.py",
    "evals/run_checkpoint_eval.py",
    "evals/run_resume_campaign_eval.py",
    "evals/run_campaign_state_schema_eval.py",
    "evals/run_resume_procedure_eval.py",
    "evals/run_failure_taxonomy_eval.py",
    "evals/run_recover_artifacts_eval.py",
    "evals/run_idempotent_reentry_eval.py",
    "evals/run_resume_fixtures_eval.py",
    "evals/run_orphan_cleanup_eval.py",
    "evals/run_orchestrate_resume_wire_eval.py",
    "evals/run_metrics_rollup_eval.py",
    "evals/run_usefulness_scorecard_eval.py",
    "evals/run_budget_track_eval.py",
    "evals/run_idea_hit_rate_eval.py",
    "evals/run_comparison_metrics_eval.py",
    "evals/run_metrics_fixtures_eval.py",
    "evals/run_metrics_dashboard_eval.py",
    "evals/run_scorecard_metrics_merge_eval.py",
    "evals/run_usefulness_summary_eval.py",
    "evals/run_comparison_comprehensive_eval.py",
]

def run_suite(root: Path, rel: str) -> dict:
    path = root / rel
    if not path.is_file():
        return {"suite": rel, "decision": "SKIP", "reasons": ["missing runner"]}
    t0 = time.time()
    proc = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, cwd=str(root))
    dt = time.time() - t0
    try:
        payload = json.loads(proc.stdout or "{}")
        decision = payload.get("decision", "FAIL")
    except json.JSONDecodeError:
        payload = {"stdout": proc.stdout[-2000:], "stderr": proc.stderr[-2000:]}
        decision = "FAIL"
    return {
        "suite": rel,
        "decision": decision if proc.returncode == 0 or decision == "PASS" else ("PASS" if decision=="PASS" else "FAIL"),
        "exit_code": proc.returncode,
        "seconds": round(dt, 3),
        "payload": payload,
    }

def main(argv=None)->int:
    ap=argparse.ArgumentParser(description="Unified eval harness")
    ap.add_argument("--root", type=Path, default=None)
    ap.add_argument("--suite", action="append", default=None, help="Relative suite path; default all known")
    ap.add_argument("--json-out", type=Path, default=None)
    args=ap.parse_args(argv)
    root = (args.root or Path(__file__).resolve().parents[1]).resolve()
    suites = args.suite or DEFAULT_SUITES
    results = [run_suite(root, s) for s in suites]
    # SKIP does not fail harness; FAIL does
    fails = [r for r in results if r["decision"] == "FAIL"]
    out = {
        "decision": "PASS" if not fails else "FAIL",
        "root": str(root),
        "suites_run": len(results),
        "suites_failed": len(fails),
        "results": results,
        "harness": "run_harness",
        "version": 1,
    }
    text = json.dumps(out, indent=2)
    print(text)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(text + "\n", encoding="utf-8")
    return 0 if out["decision"] == "PASS" else 1
if __name__=="__main__": raise SystemExit(main())
