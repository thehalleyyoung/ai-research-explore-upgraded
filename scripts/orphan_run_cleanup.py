#!/usr/bin/env python3
"""Find and optionally remove orphan explore run dirs not referenced by checkpoints."""
from __future__ import annotations
import argparse, json, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from checkpoint import list_checkpoints, checkpoint_dir  # type: ignore

DEFAULT_RUN_GLOBS = ("explore_runs/*", "runs/*", ".explore_runs/*")

def referenced_paths(root: Path) -> set[str]:
    refs: set[str] = set()
    for item in list_checkpoints(root):
        path = Path(item["path"])
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        for rel in (data.get("artifacts") or {}).values():
            p = Path(rel)
            if not p.is_absolute():
                p = (root / rel).resolve()
            else:
                p = p.resolve()
            refs.add(str(p))
            if p.is_file():
                refs.add(str(p.parent))
    return refs

def discover_run_dirs(root: Path, patterns: list[str]) -> list[Path]:
    found: list[Path] = []
    for pat in patterns:
        found.extend([p for p in root.glob(pat) if p.is_dir()])
    # unique
    uniq = []
    seen = set()
    for p in found:
        rp = p.resolve()
        if rp not in seen:
            seen.add(rp)
            uniq.append(p)
    return uniq

def scan(root: Path, patterns: list[str]) -> dict:
    refs = referenced_paths(root)
    runs = discover_run_dirs(root, patterns)
    orphans = []
    kept = []
    for p in runs:
        rp = str(p.resolve())
        if rp in refs or any(rp.startswith(r + "/") or r.startswith(rp + "/") for r in refs):
            kept.append({"path": str(p), "reason": "referenced_by_checkpoint"})
        else:
            orphans.append({"path": str(p), "reason": "no_checkpoint_reference"})
    return {
        "decision": "PASS",
        "root": str(root),
        "referenced_count": len(refs),
        "run_dirs": len(runs),
        "orphans": orphans,
        "kept": kept,
        "orphan_count": len(orphans),
        "gate": "orphan_run_cleanup",
        "version": 1,
    }

def cleanup(root: Path, patterns: list[str], dry_run: bool) -> dict:
    report = scan(root, patterns)
    removed = []
    for o in report["orphans"]:
        p = Path(o["path"])
        if dry_run:
            removed.append({"path": str(p), "action": "would_remove"})
        else:
            shutil.rmtree(p)
            removed.append({"path": str(p), "action": "removed"})
    report["dry_run"] = dry_run
    report["removed"] = removed
    report["decision"] = "PASS"
    return report

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Orphan explore run cleanup")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--pattern", action="append", default=None,
                    help="Glob under root (repeatable). Default: explore_runs/* runs/* .explore_runs/*")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true", help="Actually delete orphans")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    patterns = args.pattern or list(DEFAULT_RUN_GLOBS)
    if args.apply and args.dry_run:
        print(json.dumps({"decision": "FAIL", "error": "use only one of --dry-run / --apply"}))
        return 1
    if args.apply:
        out = cleanup(root, patterns, dry_run=False)
    else:
        # default dry-run scan
        out = cleanup(root, patterns, dry_run=True)
        out["hint"] = "Re-run with --apply to delete orphans"
    print(json.dumps(out, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
