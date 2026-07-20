#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
NAME="${1:-ai-research-explore-upgraded}"
DRY=0
VERIFY=1
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1; shift ;;
    --no-verify) VERIFY=0; shift ;;
    --name) NAME="${2:-}"; shift 2 ;;
    -h|--help)
      cat <<EOF
usage: bash install.sh [NAME] [--dry-run] [--no-verify]

Dual-install into ~/.claude/skills/NAME and ~/.cursor/skills/NAME.
Default NAME=$NAME
Verifies SKILL.md and key scripts exist in both destinations unless --no-verify.
EOF
      exit 0 ;;
    *)
      if [[ "$1" != --* ]]; then NAME="$1"; shift; else echo "unknown arg: $1" >&2; exit 2; fi
      ;;
  esac
done

REQUIRED_REL=(
  "SKILL.md"
  "scripts/verify_gate.py"
  "scripts/verify_phase.py"
  "evals/run_harness.py"
  "install.sh"
)

run_dual() {
  if [ -f "$ROOT/scripts/install_skill_dual.sh" ]; then
    local args=("$ROOT" --name "$NAME")
    if [ "$DRY" -eq 1 ]; then args+=(--dry-run); fi
    bash "$ROOT/scripts/install_skill_dual.sh" "${args[@]}"
  else
    echo "error: missing scripts/install_skill_dual.sh" >&2
    exit 1
  fi
}

verify_dest() {
  local dest="$1"
  local missing=0
  local parent
  parent="$(dirname "$dest")"
  if [ ! -d "$parent" ]; then
    echo "error: DESTINATION_MISSING_PARENT: skills parent dir does not exist: $parent" >&2
    echo "hint: mkdir -p "$parent" then re-run bash install.sh $NAME" >&2
    return 1
  fi
  if [ ! -d "$dest" ]; then
    echo "error: DESTINATION_MISSING: expected install tree at $dest" >&2
    echo "hint: dual-install did not create destination; check install_skill_dual.sh output" >&2
    return 1
  fi
  for rel in "${REQUIRED_REL[@]}"; do
    if [ ! -e "$dest/$rel" ]; then
      echo "error: DESTINATION_INCOMPLETE: MISSING in $dest: $rel" >&2
      echo "hint: bash uninstall.sh $NAME && bash install.sh $NAME" >&2
      missing=1
    fi
  done
  return $missing
}

run_dual

if [ "$DRY" -eq 1 ]; then
  echo "dry-run complete; skipped verify"
  exit 0
fi

CLAUDE_DEST="${HOME}/.claude/skills/${NAME}"
CURSOR_DEST="${HOME}/.cursor/skills/${NAME}"

if [ "$VERIFY" -eq 1 ]; then
  ok=0
  verify_dest "$CLAUDE_DEST" || ok=1
  verify_dest "$CURSOR_DEST" || ok=1
  if [ "$ok" -ne 0 ]; then
    echo "error: dual-install verification FAILED" >&2
    exit 1
  fi
fi

RECEIPT="$ROOT/forge/install_receipt.json"
mkdir -p "$(dirname "$RECEIPT")"
cat > "$RECEIPT" <<EOF
{
  "name": "$NAME",
  "claude": "$CLAUDE_DEST",
  "cursor": "$CURSOR_DEST",
  "verified": $([ "$VERIFY" -eq 1 ] && echo true || echo false),
  "required": $(printf '%s\n' "${REQUIRED_REL[@]}" | python3 -c 'import json,sys; print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')
}
EOF
echo "install verified: $CLAUDE_DEST"
echo "install verified: $CURSOR_DEST"
echo "receipt: $RECEIPT"
echo "next: python3 scripts/post_install_smoke.py --name $NAME"

