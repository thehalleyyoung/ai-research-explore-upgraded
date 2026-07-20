#!/usr/bin/env python3
"""Partial artifact recovery: inventory checkpoint artifacts and propose/repair paths."""
from __future__ import annotations
import argparse, json, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from checkpoint import load_checkpoint, write_checkpoint, build_checkpoint  # type: ignore

def inventory(root: Path, checkpoint: dict) -> dict:
    arts = checkpoint.get("artifacts") or {}
    items = []
    for key, rel in arts.items():
        p = Path(rel)
        if not p.is_absolute():
            p = root / rel
        exists = p.exists()
        size = None
        if exists and p.is_file():
            size = p.stat().st_size
        elif exists and p.is_dir():
            size = sum(f.stat().st_size for f in p.rglob("*") if f.is_file())
        items.append({
            "key": key,
            "path": str(p),
            "exists": exists,
            "bytes": size,
            "recoverable_from_backup": (root / ".explore_artifact_backup" / key).exists(),
        })
    missing = [i for i in items if not i["exists"]]
    present = [i for i in items if i["exists"]]
    return {
        "decision": "PASS" if not missing else "PARTIAL",
        "present": present,
        "missing": missing,
        "checkpoint_id": checkpoint.get("checkpoint_id"),
        "gate": "recover_artifacts_inventory",
    }

def restore_from_backup(root: Path, key: str, dest_rel: str) -> dict:
    backup = root / ".explore_artifact_backup" / key
    dest = root / dest_rel
    if not backup.exists():
        return {"ok": False, "key": key, "error": f"no backup at {backup}"}
    dest.parent.mkdir(parents=True, exist_ok=True)
    if backup.is_dir():
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(backup, dest)
    else:
        shutil.copy2(backup, dest)
    return {"ok": True, "key": key, "restored_to": str(dest)}

def backup_existing(root: Path, key: str, src_rel: str) -> dict:
    src = root / src_rel if not Path(src_rel).is_absolute() else Path(src_rel)
    if not src.exists():
        return {"ok": False, "error": f"cannot backup missing {src}"}
    dest = root / ".explore_artifact_backup" / key
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        if dest.is_dir():
            shutil.rmtree(dest)
        else:
            dest.unlink()
    if src.is_dir():
        shutil.copytree(src, dest)
    else:
        shutil.copy2(src, dest)
    return {"ok": True, "backup": str(dest)}

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Partial artifact recovery for resume")
    sub = ap.add_subparsers(dest="cmd", required=True)
    inv = sub.add_parser("inventory")
    inv.add_argument("--root", type=Path, default=Path("."))
    inv.add_argument("--id", default=None)
    bak = sub.add_parser("backup")
    bak.add_argument("--root", type=Path, default=Path("."))
    bak.add_argument("--key", required=True)
    bak.add_argument("--path", required=True)
    rst = sub.add_parser("restore")
    rst.add_argument("--root", type=Path, default=Path("."))
    rst.add_argument("--key", required=True)
    rst.add_argument("--path", required=True)
    rst.add_argument("--write-checkpoint", action="store_true")
    rst.add_argument("--campaign-id", default=None)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    if args.cmd == "inventory":
        try:
            cp = load_checkpoint(root, args.id)
        except FileNotFoundError as e:
            print(json.dumps({"decision": "FAIL", "error": str(e)}))
            return 1
        print(json.dumps(inventory(root, cp), indent=2))
        return 0
    if args.cmd == "backup":
        print(json.dumps(backup_existing(root, args.key, args.path), indent=2))
        return 0
    if args.cmd == "restore":
        result = restore_from_backup(root, args.key, args.path)
        out = {"decision": "PASS" if result.get("ok") else "FAIL", "result": result}
        if args.write_checkpoint and result.get("ok"):
            cid = args.campaign_id or "recovered"
            payload = build_checkpoint(
                campaign_id=cid, phase="explore", status="partial",
                artifacts={args.key: args.path},
                notes="restored from .explore_artifact_backup",
                failure={"code": "ARTIFACT_PARTIAL", "taxonomy": "explore", "message": "recovered"},
            )
            path = write_checkpoint(root, payload)
            out["checkpoint_path"] = str(path)
        print(json.dumps(out, indent=2))
        return 0 if out["decision"] == "PASS" else 1
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
