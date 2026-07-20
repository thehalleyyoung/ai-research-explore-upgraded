#!/usr/bin/env python3
"""Check explore_outputs required/optional artifact completeness."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

REQUIRED = (
    "SCIENTIFIC_CHANGELOG.md",
    "COMPARABILITY_REPORT.md",
)
OPTIONAL = (
    "TRANSPLANT_SMOKE_REPORT.md",
    "CLAIM_LEDGER.json",
    "LITERATURE_CONTRAST.md",
    "BASELINE_FREEZE.json",
    "VERIFY_GATE_REPORT.json",
    "campaign_meta.json",
)

def evaluate(root: Path, *, require_optional: list[str] | None = None) -> dict:
    explore = root / "explore_outputs"
    reasons, checks = [], {}
    if not explore.is_dir():
        return {"decision":"FAIL","reasons":["explore_outputs/ missing"],"gate":"artifact_completeness"}
    present, missing = [], []
    for name in REQUIRED:
        p = explore / name
        ok = p.is_file() and len(p.read_text(encoding="utf-8").strip()) >= 20
        checks[name] = "PASS" if ok else "FAIL"
        (present if ok else missing).append(name)
        if not ok: reasons.append(f"required missing/thin: {name}")
    opt_req = require_optional or []
    optional_present = []
    for name in OPTIONAL:
        p = explore / name
        if p.is_file():
            optional_present.append(name)
            checks[f"optional:{name}"] = "PRESENT"
        else:
            checks[f"optional:{name}"] = "ABSENT"
            if name in opt_req:
                reasons.append(f"required-optional missing: {name}")
    return {
        "decision":"PASS" if not reasons else "FAIL",
        "reasons": reasons,
        "checks": checks,
        "required_missing": missing,
        "optional_present": optional_present,
        "root": str(root),
        "gate": "artifact_completeness",
        "version": 1,
    }

def main(argv=None)->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--require-optional", action="append", default=[])
    args=ap.parse_args(argv)
    out=evaluate(args.root.resolve(), require_optional=args.require_optional)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__=="__main__": raise SystemExit(main())
