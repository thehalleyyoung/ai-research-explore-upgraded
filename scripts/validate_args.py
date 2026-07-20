#!/usr/bin/env python3
"""Validate slash / CLI intent args for ai-research-explore-upgraded."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

INTENTS = {
    "freeze": {
        "triggers": ("freeze", "campaign"),
        "required_any": ("current_research", "task_family", "dataset"),
        "hint": "freeze needs current_research + task_family + dataset (or campaign.json path)",
    },
    "explore": {
        "triggers": ("explore", "candidate"),
        "required_any": ("campaign", "explore_outputs"),
        "hint": "explore expects frozen campaign or --campaign path",
    },
    "verify": {
        "triggers": ("verify", "pre-done", "predone"),
        "required_any": ("verify", "smoke", "claim"),
        "hint": "verify maps to verify_phase / pre_done_status",
    },
    "resume": {
        "triggers": ("resume", "continue"),
        "required_any": ("resume", "checkpoint", "continue"),
        "hint": "resume expects checkpoint or last explore_outputs",
    },
    "audit": {
        "triggers": ("audit", "claims", "ledger"),
        "required_any": ("audit", "claim", "ledger"),
        "hint": "audit maps to claim_ledger + scientific_claim_audit",
    },
}

KNOWN_FLAGS = {
    "--campaign", "--root", "--require-smoke", "--require-claim-ledger",
    "--json", "--dry-run", "--checkpoint", "--from-checkpoint",
}

def detect_intent(tokens: list[str]) -> str | None:
    low = " ".join(tokens).lower()
    for intent, meta in INTENTS.items():
        for t in meta["triggers"]:
            if t in low.split() or t in low:
                return intent
    return None

def validate(raw: str) -> dict:
    tokens = [t for t in re.split(r"\s+", raw.strip()) if t]
    findings = []
    unknown_flags = [t for t in tokens if t.startswith("--") and t.split("=")[0] not in KNOWN_FLAGS]
    for f in unknown_flags:
        findings.append({"level": "warn", "code": "unknown_flag", "flag": f,
                         "message": f"Unknown flag {f}; known: {sorted(KNOWN_FLAGS)}"})
    intent = detect_intent(tokens)
    if intent is None:
        findings.append({
            "level": "error", "code": "missing_intent",
            "message": "Could not detect intent. Use freeze|explore|verify|resume|audit.",
            "hint": "argument-hint: [freeze|explore|verify|resume|audit] [campaign fields or flags]",
        })
    else:
        meta = INTENTS[intent]
        low = " ".join(tokens).lower()
        # soft required: at least one cue beyond the trigger word, or a --campaign/--root flag
        has_cue = any(k.replace("_", "-") in low or k in low for k in meta["required_any"])
        has_flag = any(t.startswith("--campaign") or t.startswith("--root") or t.startswith("--checkpoint") for t in tokens)
        has_path = any(t.endswith(".json") for t in tokens)
        if intent in ("freeze", "explore", "resume") and not (has_cue or has_flag or has_path or len(tokens) >= 3):
            findings.append({
                "level": "error", "code": "thin_args",
                "intent": intent,
                "message": meta["hint"],
            })
        findings.append({"level": "info", "code": "intent", "intent": intent})
    errors = [f for f in findings if f["level"] == "error"]
    return {
        "decision": "PASS" if not errors else "FAIL",
        "intent": intent,
        "raw": raw,
        "tokens": tokens,
        "findings": findings,
        "gate": "validate_args",
        "version": 1,
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Validate slash/CLI args for ai-research-explore-upgraded intents"
    )
    ap.add_argument("args", nargs="*", help="Raw args after the skill slash")
    ap.add_argument("--raw", default=None, help="Single string of args to validate")
    ap.add_argument("--schema", action="store_true", help="Print intents schema JSON and exit")
    args = ap.parse_args(argv)
    if args.schema:
        print(json.dumps({"intents": INTENTS, "known_flags": sorted(KNOWN_FLAGS)}, indent=2))
        return 0
    raw = args.raw if args.raw is not None else " ".join(args.args)
    if not raw.strip():
        out = {
            "decision": "FAIL",
            "findings": [{"level": "error", "code": "empty",
                          "message": "No args provided. Expected freeze|explore|verify|resume|audit …"}],
            "gate": "validate_args",
        }
        print(json.dumps(out, indent=2))
        return 1
    out = validate(raw)
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
