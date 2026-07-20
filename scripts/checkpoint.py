#!/usr/bin/env python3
"""Write / read / list campaign checkpoints for resume-safe explore loops."""
from __future__ import annotations
import argparse, hashlib, json, time, uuid
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
DEFAULT_DIRNAME = ".explore_checkpoints"

def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def checkpoint_dir(root: Path) -> Path:
    return root / DEFAULT_DIRNAME

def _sha(obj: Any) -> str:
    blob = json.dumps(obj, sort_keys=True, default=str).encode()
    return hashlib.sha256(blob).hexdigest()[:16]

def build_checkpoint(
    *,
    campaign_id: str,
    phase: str,
    status: str,
    artifacts: dict[str, str] | None = None,
    cursor: dict[str, Any] | None = None,
    failure: dict[str, Any] | None = None,
    notes: str = "",
) -> dict:
    payload = {
        "schema_version": SCHEMA_VERSION,
        "checkpoint_id": str(uuid.uuid4()),
        "created_at": _now(),
        "campaign_id": campaign_id,
        "phase": phase,
        "status": status,  # ok | blocked | failed | partial
        "artifacts": artifacts or {},
        "cursor": cursor or {},
        "failure": failure,
        "notes": notes,
    }
    payload["content_sha16"] = _sha({k: v for k, v in payload.items() if k != "content_sha16"})
    return payload

def write_checkpoint(root: Path, payload: dict) -> Path:
    d = checkpoint_dir(root)
    d.mkdir(parents=True, exist_ok=True)
    path = d / f"{payload['checkpoint_id']}.json"
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    latest = d / "LATEST.json"
    latest.write_text(json.dumps({"checkpoint_id": payload["checkpoint_id"], "path": str(path),
                                  "campaign_id": payload.get("campaign_id"),
                                  "phase": payload.get("phase"),
                                  "status": payload.get("status"),
                                  "created_at": payload.get("created_at")}, indent=2) + "\n",
                      encoding="utf-8")
    # also mirror into campaign_state pointer
    state_path = root / "campaign_state.json"
    state = {}
    if state_path.is_file():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            state = {}
    state.update({
        "schema_version": state.get("schema_version", 1),
        "campaign_id": payload.get("campaign_id"),
        "last_checkpoint_id": payload["checkpoint_id"],
        "last_checkpoint_path": str(path),
        "phase": payload.get("phase"),
        "status": payload.get("status"),
        "updated_at": payload.get("created_at"),
    })
    state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    return path

def load_checkpoint(root: Path, checkpoint_id: str | None = None) -> dict:
    d = checkpoint_dir(root)
    if checkpoint_id:
        path = d / f"{checkpoint_id}.json"
        if not path.is_file():
            raise FileNotFoundError(f"checkpoint not found: {path}")
        return json.loads(path.read_text(encoding="utf-8"))
    latest = d / "LATEST.json"
    if not latest.is_file():
        raise FileNotFoundError(f"no LATEST checkpoint under {d}")
    meta = json.loads(latest.read_text(encoding="utf-8"))
    path = Path(meta["path"])
    if not path.is_file():
        path = d / f"{meta['checkpoint_id']}.json"
    return json.loads(path.read_text(encoding="utf-8"))

def list_checkpoints(root: Path) -> list[dict]:
    d = checkpoint_dir(root)
    if not d.is_dir():
        return []
    out = []
    for p in sorted(d.glob("*.json")):
        if p.name == "LATEST.json":
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        out.append({
            "checkpoint_id": data.get("checkpoint_id"),
            "phase": data.get("phase"),
            "status": data.get("status"),
            "created_at": data.get("created_at"),
            "path": str(p),
        })
    return out

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Campaign checkpoint write/read/list")
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write", help="Write a checkpoint")
    w.add_argument("--root", type=Path, default=Path("."))
    w.add_argument("--campaign-id", required=True)
    w.add_argument("--phase", required=True, help="freeze|explore|verify|audit|…")
    w.add_argument("--status", default="ok", choices=["ok", "blocked", "failed", "partial"])
    w.add_argument("--artifact", action="append", default=[], help="key=path")
    w.add_argument("--cursor-json", default="{}", help="JSON cursor object")
    w.add_argument("--failure-json", default=None)
    w.add_argument("--notes", default="")
    r = sub.add_parser("read", help="Read latest or specific checkpoint")
    r.add_argument("--root", type=Path, default=Path("."))
    r.add_argument("--id", default=None)
    l = sub.add_parser("list", help="List checkpoints")
    l.add_argument("--root", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    if args.cmd == "write":
        arts = {}
        for item in args.artifact:
            if "=" not in item:
                print(json.dumps({"decision": "FAIL", "error": f"bad --artifact {item}"}))
                return 1
            k, v = item.split("=", 1)
            arts[k] = v
        failure = json.loads(args.failure_json) if args.failure_json else None
        cursor = json.loads(args.cursor_json)
        payload = build_checkpoint(
            campaign_id=args.campaign_id, phase=args.phase, status=args.status,
            artifacts=arts, cursor=cursor, failure=failure, notes=args.notes,
        )
        path = write_checkpoint(args.root.resolve(), payload)
        print(json.dumps({"decision": "PASS", "path": str(path), "checkpoint": payload}, indent=2))
        return 0
    if args.cmd == "read":
        try:
            payload = load_checkpoint(args.root.resolve(), args.id)
        except FileNotFoundError as e:
            print(json.dumps({"decision": "FAIL", "error": str(e)}))
            return 1
        print(json.dumps({"decision": "PASS", "checkpoint": payload}, indent=2))
        return 0
    if args.cmd == "list":
        items = list_checkpoints(args.root.resolve())
        print(json.dumps({"decision": "PASS", "count": len(items), "checkpoints": items}, indent=2))
        return 0
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
