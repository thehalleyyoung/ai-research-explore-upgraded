#!/usr/bin/env python3
"""Independent verification gate before explore campaigns may claim done.

Refuses false-done: presence of explore_outputs alone is not success. Checks
required artifacts, optional smoke/comparability/claim-ledger signals, and
blocks claimed_done when any required check fails.

Exit 0 = PASS, 1 = FAIL. Always prints a JSON decision object.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_ARTIFACTS = (
    "SCIENTIFIC_CHANGELOG.md",
    "COMPARABILITY_REPORT.md",
)

OPTIONAL_STRONG_SIGNALS = (
    "TRANSPLANT_SMOKE_REPORT.md",
    "CLAIM_LEDGER.json",
    "VERIFY_GATE_REPORT.json",
)


def _read_json(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def _nonempty_file(path: Path, min_chars: int = 40) -> bool:
    if not path.is_file():
        return False
    try:
        return len(path.read_text(encoding="utf-8").strip()) >= min_chars
    except OSError:
        return False


def evaluate_explore_root(
    root: Path,
    *,
    require_smoke: bool = False,
    require_claim_ledger: bool = False,
    require_comparability: bool = True,
    allow_claimed_done: bool = True,
) -> dict[str, Any]:
    """Evaluate an explore campaign directory (repo root or fixture root)."""
    reasons: list[str] = []
    checks: dict[str, str] = {}
    explore = root / "explore_outputs"
    if not explore.is_dir():
        reasons.append("missing explore_outputs/ directory")
        checks["explore_outputs"] = "FAIL"
    else:
        checks["explore_outputs"] = "PASS"

    for name in REQUIRED_ARTIFACTS:
        path = explore / name
        ok = _nonempty_file(path)
        checks[name] = "PASS" if ok else "FAIL"
        if not ok:
            reasons.append(f"missing or empty required artifact: explore_outputs/{name}")

    smoke = explore / "TRANSPLANT_SMOKE_REPORT.md"
    if require_smoke:
        ok = _nonempty_file(smoke)
        checks["smoke"] = "PASS" if ok else "FAIL"
        if not ok:
            reasons.append("require_smoke: TRANSPLANT_SMOKE_REPORT.md missing or empty")
    else:
        checks["smoke"] = "PASS" if _nonempty_file(smoke) else "SKIP"

    ledger_path = explore / "CLAIM_LEDGER.json"
    ledger = _read_json(ledger_path)
    if require_claim_ledger:
        if ledger is None:
            checks["claim_ledger"] = "FAIL"
            reasons.append("require_claim_ledger: CLAIM_LEDGER.json missing or invalid")
        else:
            unverified = [
                c
                for c in (ledger.get("claims") or [])
                if isinstance(c, dict) and c.get("status") not in ("verified", "retracted", "deferred")
            ]
            if unverified:
                checks["claim_ledger"] = "FAIL"
                reasons.append(
                    f"claim_ledger has {len(unverified)} unverified claim(s); "
                    "status must be verified|retracted|deferred before done"
                )
            else:
                checks["claim_ledger"] = "PASS"
    else:
        checks["claim_ledger"] = "PASS" if ledger is not None else "SKIP"

    if require_comparability:
        comp = explore / "COMPARABILITY_REPORT.md"
        text = comp.read_text(encoding="utf-8") if comp.is_file() else ""
        needs = ("baseline", "metric", "split")
        missing_tokens = [t for t in needs if t.lower() not in text.lower()]
        if missing_tokens:
            checks["comparability_substance"] = "FAIL"
            reasons.append(
                "COMPARABILITY_REPORT.md lacks substance tokens: " + ", ".join(missing_tokens)
            )
        else:
            checks["comparability_substance"] = "PASS"
    else:
        checks["comparability_substance"] = "SKIP"

    meta = _read_json(explore / "campaign_meta.json") or {}
    claimed = bool(meta.get("claimed_done")) or bool(
        (root / "CLAIMED_DONE").exists()
    )
    checks["claimed_done"] = "SET" if claimed else "UNSET"
    if claimed and reasons and not allow_claimed_done:
        reasons.append("claimed_done with failing checks — false-done refused")
    elif claimed and reasons:
        reasons.append("claimed_done with failing checks — false-done refused")

    decision = "PASS" if not reasons else "FAIL"
    return {
        "decision": decision,
        "reasons": reasons,
        "checks": checks,
        "root": str(root),
        "explore_outputs": str(explore),
        "optional_signals_present": [
            n for n in OPTIONAL_STRONG_SIGNALS if (explore / n).is_file()
        ],
        "gate": "verify_gate",
        "version": 1,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Independent verification gate before explore done claims"
    )
    ap.add_argument(
        "--root",
        type=Path,
        default=Path("."),
        help="Campaign / fixture root containing explore_outputs/",
    )
    ap.add_argument("--require-smoke", action="store_true")
    ap.add_argument("--require-claim-ledger", action="store_true")
    ap.add_argument(
        "--no-require-comparability",
        action="store_true",
        help="Disable comparability substance token check",
    )
    ap.add_argument(
        "--write-report",
        type=Path,
        default=None,
        help="Optional path to write VERIFY_GATE_REPORT.json",
    )
    ap.add_argument("--json", action="store_true", default=True)
    args = ap.parse_args(argv)

    result = evaluate_explore_root(
        args.root.resolve(),
        require_smoke=args.require_smoke,
        require_claim_ledger=args.require_claim_ledger,
        require_comparability=not args.no_require_comparability,
    )
    out_text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    sys.stdout.write(out_text)

    if args.write_report is not None:
        args.write_report.parent.mkdir(parents=True, exist_ok=True)
        args.write_report.write_text(out_text, encoding="utf-8")

    return 0 if result["decision"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
