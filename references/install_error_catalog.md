# Install error catalog (missing destinations)

Machine- and human-readable codes used by install/uninstall/smoke/doctor.

| Code | Where | Meaning | Fix |
|------|-------|---------|-----|
| `DESTINATION_MISSING_PARENT` | `install.sh` | `~/.claude/skills` or `~/.cursor/skills` parent absent | `mkdir -p` parent; retry install |
| `DESTINATION_MISSING` | `install.sh` | Expected skill dir not created | Inspect `install_skill_dual.sh`; retry |
| `DESTINATION_INCOMPLETE` | `install.sh` | Dir exists but REQUIRED_REL file missing | `uninstall.sh` then `install.sh` |
| `dest:* ok=false` | `doctor.py` / smoke | Dest missing or no SKILL.md | Install or fix `--name` |
| uninstall refuse | `uninstall.sh` | Dest does not look like this skill | Correct name or `--force` |

## Example stderr

```text
error: DESTINATION_INCOMPLETE: MISSING in /Users/you/.claude/skills/ai-research-explore-upgraded: scripts/verify_gate.py
hint: bash uninstall.sh ai-research-explore-upgraded && bash install.sh ai-research-explore-upgraded
```

## COMPARISON

See `COMPARISON.md` § Install UX (T3) for incumbent vs upgraded matrix.
