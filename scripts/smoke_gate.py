#!/usr/bin/env python3
"""Parse TRANSPLANT_SMOKE_REPORT.md and fail closed on structural smoke failures."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

STATUS_RE = re.compile(r"(?P<check>[\w\- /]+):\s*(?P<status>passed|failed|planned|skipped|blocked)", re.I)
BLOCKING = frozenset({"failed", "blocked"})

def evaluate(report: Path, *, allow_planned: bool = True) -> dict:
    reasons, checks = [], {}
    if not report.is_file():
        return {"decision": "FAIL", "reasons": ["TRANSPLANT_SMOKE_REPORT.md missing"], "checks": {"exists": "FAIL"}, "gate": "smoke_gate"}
    text = report.read_text(encoding="utf-8")
    checks["exists"] = "PASS"
    found = {}
    for m in STATUS_RE.finditer(text):
        name = m.group("check").strip().lower()
        st = m.group("status").lower()
        found[name] = st
    if not found:
        reasons.append("no status lines matched (expected 'check: passed|failed|planned|...')")
        checks["parsed"] = "FAIL"
    else:
        checks["parsed"] = "PASS"
    for name, st in found.items():
        checks[f"check:{name}"] = st.upper()
        if st in BLOCKING:
            reasons.append(f"blocking smoke status: {name}={st}")
        if st == "planned" and not allow_planned:
            reasons.append(f"planned not allowed: {name}")
    # Prefer at least syntax or import style signal when code touched — soft hint
    soft = any(k for k in found if "syntax" in k or "import" in k or "short-run" in k or "short run" in k)
    checks["core_signal"] = "PASS" if soft else "WARN"
    if found and not soft:
        reasons.append("no core smoke signal (syntax/import/short-run); report incomplete")
    return {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons, "checks": checks,
            "parsed_statuses": found, "path": str(report), "gate": "smoke_gate", "version": 1}

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--report", type=Path, default=None)
    ap.add_argument("--disallow-planned", action="store_true")
    args = ap.parse_args(argv)
    report = args.report or (args.root.resolve()/"explore_outputs"/"TRANSPLANT_SMOKE_REPORT.md")
    out = evaluate(report, allow_planned=not args.disallow_planned)
    print(json.dumps(out, indent=2)); return 0 if out["decision"]=="PASS" else 1
if __name__ == "__main__":
    raise SystemExit(main())
