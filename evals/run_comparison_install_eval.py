#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    reasons = []
    cmp = (ROOT / "COMPARISON.md").read_text(encoding="utf-8")
    for needle in ("## Install UX (T3)", "DESTINATION_MISSING", "post_install_smoke", "uninstall.sh", "doctor.py"):
        if needle not in cmp:
            reasons.append(f"COMPARISON.md missing {needle}")
    cat = ROOT / "references" / "install_error_catalog.md"
    if not cat.is_file():
        reasons.append("missing install_error_catalog.md")
    else:
        ct = cat.read_text(encoding="utf-8")
        for needle in ("DESTINATION_INCOMPLETE", "DESTINATION_MISSING_PARENT", "uninstall"):
            if needle not in ct:
                reasons.append(f"catalog missing {needle}")
    ins = (ROOT / "install.sh").read_text(encoding="utf-8")
    if "DESTINATION_MISSING" not in ins and "DESTINATION_INCOMPLETE" not in ins:
        reasons.append("install.sh missing destination error codes")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if "install_error_catalog" not in skill and "DESTINATION_" not in skill:
        # allow pointer via COMPARISON
        if "Install UX" not in skill and "install error" not in skill.lower():
            reasons.append("SKILL should point to install error catalog or COMPARISON install UX")
    out = {"decision": "PASS" if not reasons else "FAIL", "reasons": reasons}
    print(json.dumps(out, indent=2))
    return 0 if out["decision"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
