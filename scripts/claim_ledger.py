#!/usr/bin/env python3
"""Claim ledger for explore campaigns — structured claim↔evidence tracking.

Operations:
  init     Create empty CLAIM_LEDGER.json
  add      Append a claim
  set      Update claim status
  audit    Fail if any claim is not verified|retracted|deferred
  summarize  Print human-readable summary

Statuses: proposed | unverified | verified | retracted | deferred
Done-time allowed: verified | retracted | deferred
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import uuid
from pathlib import Path
from typing import Any

ALLOWED_DONE = frozenset({"verified", "retracted", "deferred"})
ALL_STATUSES = frozenset({"proposed", "unverified", "verified", "retracted", "deferred"})


def ledger_path(root: Path) -> Path:
    return root / "explore_outputs" / "CLAIM_LEDGER.json"


def load(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"version": 1, "claims": [], "updated_at": None}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit("CLAIM_LEDGER.json must be an object")
    data.setdefault("version", 1)
    data.setdefault("claims", [])
    return data


def save(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def cmd_init(root: Path) -> dict[str, Any]:
    path = ledger_path(root)
    data = {"version": 1, "claims": [], "updated_at": None}
    save(path, data)
    return {"decision": "PASS", "action": "init", "path": str(path), "claims": 0}


def cmd_add(root: Path, text: str, status: str, evidence: list[str], claim_id: str | None) -> dict[str, Any]:
    if status not in ALL_STATUSES:
        return {"decision": "FAIL", "reasons": [f"invalid status {status}"]}
    path = ledger_path(root)
    data = load(path)
    cid = claim_id or f"c-{uuid.uuid4().hex[:8]}"
    if any(c.get("id") == cid for c in data["claims"]):
        return {"decision": "FAIL", "reasons": [f"duplicate id {cid}"]}
    data["claims"].append(
        {
            "id": cid,
            "text": text,
            "status": status,
            "evidence": evidence,
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
    )
    save(path, data)
    return {"decision": "PASS", "action": "add", "id": cid, "status": status}


def cmd_set(root: Path, claim_id: str, status: str, evidence: list[str] | None) -> dict[str, Any]:
    if status not in ALL_STATUSES:
        return {"decision": "FAIL", "reasons": [f"invalid status {status}"]}
    path = ledger_path(root)
    data = load(path)
    found = None
    for c in data["claims"]:
        if c.get("id") == claim_id:
            found = c
            break
    if found is None:
        return {"decision": "FAIL", "reasons": [f"unknown claim id {claim_id}"]}
    found["status"] = status
    if evidence is not None:
        found["evidence"] = evidence
    found["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    save(path, data)
    return {"decision": "PASS", "action": "set", "id": claim_id, "status": status}


def cmd_audit(root: Path, *, require_nonempty: bool = False) -> dict[str, Any]:
    path = ledger_path(root)
    reasons: list[str] = []
    if not path.is_file():
        reasons.append("CLAIM_LEDGER.json missing")
        return {"decision": "FAIL", "reasons": reasons, "checks": {"ledger": "FAIL"}}
    data = load(path)
    claims = data.get("claims") or []
    if require_nonempty and not claims:
        reasons.append("ledger empty but --require-nonempty set")
    bad = []
    for c in claims:
        if not isinstance(c, dict):
            bad.append("<non-object>")
            continue
        st = c.get("status")
        if st not in ALLOWED_DONE:
            bad.append(f"{c.get('id')}={st}")
        if st == "verified" and not (c.get("evidence") or []):
            reasons.append(f"verified claim {c.get('id')} has empty evidence[]")
    if bad:
        reasons.append("unverified/proposed claims remain: " + ", ".join(bad))
    return {
        "decision": "PASS" if not reasons else "FAIL",
        "reasons": reasons,
        "claim_count": len(claims),
        "blocking": bad,
        "path": str(path),
        "gate": "claim_ledger_audit",
    }


def cmd_summarize(root: Path) -> dict[str, Any]:
    path = ledger_path(root)
    data = load(path) if path.is_file() else {"claims": []}
    by_status: dict[str, int] = {}
    for c in data.get("claims") or []:
        st = str((c or {}).get("status") or "unknown")
        by_status[st] = by_status.get(st, 0) + 1
    return {
        "decision": "PASS",
        "path": str(path) if path.is_file() else None,
        "by_status": by_status,
        "claims": data.get("claims") or [],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Claim ledger for explore campaigns")
    ap.add_argument("--root", type=Path, default=Path("."))
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init")
    p_add = sub.add_parser("add")
    p_add.add_argument("--text", required=True)
    p_add.add_argument("--status", default="unverified")
    p_add.add_argument("--evidence", action="append", default=[])
    p_add.add_argument("--id", default=None)

    p_set = sub.add_parser("set")
    p_set.add_argument("--id", required=True)
    p_set.add_argument("--status", required=True)
    p_set.add_argument("--evidence", action="append", default=None)

    p_audit = sub.add_parser("audit")
    p_audit.add_argument("--require-nonempty", action="store_true")

    sub.add_parser("summarize")

    args = ap.parse_args(argv)
    root = args.root.resolve()
    if args.cmd == "init":
        out = cmd_init(root)
    elif args.cmd == "add":
        out = cmd_add(root, args.text, args.status, list(args.evidence or []), args.id)
    elif args.cmd == "set":
        out = cmd_set(root, args.id, args.status, args.evidence)
    elif args.cmd == "audit":
        out = cmd_audit(root, require_nonempty=args.require_nonempty)
    else:
        out = cmd_summarize(root)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if out.get("decision") == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
