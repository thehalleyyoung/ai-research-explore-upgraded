# Uninstall / reinstall procedure

Incumbent installs are one-way copy scripts with no safe teardown. This upgrade
adds `uninstall.sh` so dual-install destinations can be removed without
guessing paths or deleting unrelated skills.

## Why it matters

Broken dual-install leaves stale `~/.claude/skills/...` and
`~/.cursor/skills/...` trees. Re-running `install.sh` overwrites, but agents
and humans often need a clean uninstall first (wrong name, partial install,
doctor FAIL on dest).

## Commands

```bash
# Preview
bash uninstall.sh ai-research-explore-upgraded --dry-run

# Safe uninstall (refuses if SKILL.md does not look like this skill)
bash uninstall.sh ai-research-explore-upgraded

# Reinstall + verify
bash install.sh ai-research-explore-upgraded
python3 scripts/doctor.py --name ai-research-explore-upgraded
```

## Safety rules

1. Default name: `ai-research-explore-upgraded`.
2. Without `--force`, each destination must contain `SKILL.md` that either:
   - has frontmatter `name: <NAME>`, or
   - mentions `ai-research-explore`.
3. Missing destinations are skipped (not an error).
4. Destinations that exist but fail the look-alike check → FAIL with a hint.
5. `forge/install_receipt.json` is removed unless `--keep-receipt`.

## Reinstall checklist

| Step | Command | Expect |
|------|---------|--------|
| Uninstall | `bash uninstall.sh …` | both dests gone or skipped |
| Install | `bash install.sh …` | verify PASS + receipt |
| Doctor | `python3 scripts/doctor.py` | decision PASS |
| First run | copy `templates/campaign.default.json` | editable campaign |

## Error messages (missing / wrong destination)

| Situation | Message shape |
|-----------|---------------|
| Dest missing on uninstall | `skip (missing): …` |
| Dest exists but wrong skill | `refusing to remove … does not look like …` |
| Need override | `use --force to override` |
| Reinstall after refuse | `reinstall: bash install.sh …` |

## Agent procedure

When user says "reinstall the skill" or doctor reports dest FAIL:

1. `bash uninstall.sh --dry-run`
2. `bash uninstall.sh`
3. `bash install.sh`
4. `python3 scripts/doctor.py`
5. Do not claim install healthy until doctor PASS (or `--skip-dest` for package-only).
