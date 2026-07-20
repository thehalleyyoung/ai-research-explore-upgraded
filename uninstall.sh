#!/usr/bin/env bash
# Uninstall dual-installed skill destinations (Claude + Cursor user skills).
# Safe by default: refuses to delete unless destinations look like this skill.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
NAME="${1:-ai-research-explore-upgraded}"
DRY=0
FORCE=0
KEEP_RECEIPT=0

while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1; shift ;;
    --force) FORCE=1; shift ;;
    --keep-receipt) KEEP_RECEIPT=1; shift ;;
    --name) NAME="${2:-}"; shift 2 ;;
    -h|--help)
      cat <<EOF
usage: bash uninstall.sh [NAME] [--dry-run] [--force] [--keep-receipt]

Remove ~/.claude/skills/NAME and ~/.cursor/skills/NAME when they look like
ai-research-explore-upgraded installs (SKILL.md present + skill name match).

  --dry-run       Print planned removals only
  --force         Skip SKILL.md / name safety checks (dangerous)
  --keep-receipt  Do not delete forge/install_receipt.json
  --name NAME     Override install name (default: ai-research-explore-upgraded)

Reinstall after uninstall:
  bash install.sh \$NAME
EOF
      exit 0 ;;
    *)
      if [[ "$1" != --* ]]; then NAME="$1"; shift; else echo "unknown arg: $1" >&2; exit 2; fi
      ;;
  esac
done

NAME="$(echo "$NAME" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9-]+/-/g; s/^-+//; s/-+$//')"
CLAUDE_DEST="${HOME}/.claude/skills/${NAME}"
CURSOR_DEST="${HOME}/.cursor/skills/${NAME}"

looks_like_skill() {
  local dest="$1"
  [ -d "$dest" ] || return 1
  [ -f "$dest/SKILL.md" ] || return 1
  # Prefer name match in frontmatter when present
  if grep -qE "^name:[[:space:]]*${NAME}$" "$dest/SKILL.md" 2>/dev/null; then
    return 0
  fi
  # Fallback: description mentions explore-upgraded or research-explore
  if grep -qiE "ai-research-explore" "$dest/SKILL.md" 2>/dev/null; then
    return 0
  fi
  return 1
}

remove_dest() {
  local dest="$1"
  local label="$2"
  if [ ! -e "$dest" ]; then
    echo "skip (missing): $dest"
    return 0
  fi
  if [ "$FORCE" -eq 0 ] && ! looks_like_skill "$dest"; then
    echo "error: refusing to remove $dest — does not look like ${NAME} skill (use --force to override)" >&2
    echo "hint: expected SKILL.md with name: ${NAME} or ai-research-explore markers" >&2
    return 1
  fi
  if [ "$DRY" -eq 1 ]; then
    echo "dry-run: would remove $label -> $dest"
    return 0
  fi
  rm -rf "$dest"
  echo "removed: $dest"
}

ok=0
remove_dest "$CLAUDE_DEST" "claude" || ok=1
remove_dest "$CURSOR_DEST" "cursor" || ok=1

RECEIPT="$ROOT/forge/install_receipt.json"
if [ "$KEEP_RECEIPT" -eq 0 ] && [ -f "$RECEIPT" ] && [ "$DRY" -eq 0 ]; then
  rm -f "$RECEIPT"
  echo "removed receipt: $RECEIPT"
elif [ "$DRY" -eq 1 ] && [ -f "$RECEIPT" ] && [ "$KEEP_RECEIPT" -eq 0 ]; then
  echo "dry-run: would remove receipt $RECEIPT"
fi

if [ "$ok" -ne 0 ]; then
  echo "error: uninstall incomplete — destinations refused or blocked" >&2
  exit 1
fi

cat <<EOF
uninstall complete for name=$NAME
reinstall: bash install.sh $NAME
doctor:    python3 scripts/doctor.py --name $NAME
EOF
