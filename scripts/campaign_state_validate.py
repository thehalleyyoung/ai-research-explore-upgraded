#!/usr/bin/env python3
"""Validate campaign_state.json against schemas/campaign_state.schema.json."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

REQUIRED = ("schema_version", "campaign_id", "phase", "status", "updated_at")
PHASES = {"init", "freeze", "explore", "verify", "audit", "done", "unknown"}
STATUSES = {"ok", "blocked", "failed", "partial", "idle"}

def validate(data: dict, schema: dict | None = None) -> dict:
    findings = []
    if not isinstance(data, dict):
        return {"decision": "FAIL", "findings": [{"code": "not_object", "message": "state must be object"}]}
    for key in REQUIRED:
        if key not in data:
            findings.append({"code": "missing_required", "field": key, "message": f"missing required field {key}"})
    if "schema_version" in data and not isinstance(data["schema_version"], int):
        findings.append({"code": "type", "field": "schema_version", "message": "schema_version must be int"})
    if "phase" in data and data["phase"] not in PHASES:
        findings.append({"code": "enum", "field": "phase", "message": f"phase must be one of {sorted(PHASES)}"})
    if "status" in data and data["status"] not in STATUSES:
        findings.append({"code": "enum", "field": "status", "message": f"status must be one of {sorted(STATUSES)}"})
    if "campaign_id" in data and (not isinstance(data["campaign_id"], str) or not data["campaign_id"].strip()):
        findings.append({"code": "empty", "field": "campaign_id", "message": "campaign_id must be non-empty string"})
    # optional nested
    if "artifacts" in data and data["artifacts"] is not None and not isinstance(data["artifacts"], dict):
        findings.append({"code": "type", "field": "artifacts", "message": "artifacts must be object"})
    return {
        "decision": "PASS" if not findings else "FAIL",
        "findings": findings,
        "gate": "campaign_state_validate",
        "version": 1,
        "schema": "schemas/campaign_state.schema.json",
    }

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Validate campaign_state.json")
    ap.add_argument("--state", type=Path, required=True)
    ap.add_argument("--schema", type=Path, default=None)
    args = ap.parse_args(argv)
    try:
        data = json.loads(args.state.read_text(encoding="utf-8"))
    except Exception as e:
        print(json.dumps({"decision": "FAIL", "error": str(e)}))
        return 1
    schema = None
    if args.schema and args.schema.is_file():
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
    out = validate(data, schema)
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
