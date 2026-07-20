#!/usr/bin/env bash
# Thin UX wrapper: run verify phase after an explore root is populated.
set -euo pipefail
ROOT="${1:-.}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
exec python3 "$SCRIPT_DIR/verify_phase.py" --root "$ROOT" --require-smoke --require-claim-ledger
