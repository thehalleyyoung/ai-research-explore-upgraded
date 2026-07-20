#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCR = ROOT / "scripts" / "budget_track.py"

def main():
    reasons = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        subprocess.run([sys.executable, str(SCR), "init", "--root", str(root),
                        "--max-runs", "2", "--max-wall-minutes", "10"], check=True, capture_output=True)
        ok = subprocess.run([sys.executable, str(SCR), "add", "--root", str(root),
                             "--runs", "1", "--wall-minutes", "3"], capture_output=True, text=True)
        op = json.loads(ok.stdout or "{}")
        if op.get("decision") != "PASS":
            reasons.append(f"under budget should PASS {op}")
        bad = subprocess.run([sys.executable, str(SCR), "add", "--root", str(root),
                              "--runs", "2"], capture_output=True, text=True)
        bp = json.loads(bad.stdout or "{}")
        if bp.get("decision") != "FAIL":
            reasons.append(f"over budget should FAIL got {bp.get('decision')}")
        if not (root / "metrics" / "latency.json").is_file():
            reasons.append("latency.json not written")
    if not (ROOT / "references" / "budget_track.md").is_file():
        reasons.append("missing docs")
    if "budget_track.py" not in (ROOT / "SKILL.md").read_text():
        reasons.append("SKILL missing budget_track")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
