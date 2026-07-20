# Partial artifact recovery

When resume reports missing artifacts but backups or sibling outputs exist,
`scripts/recover_artifacts.py` inventories checkpoint paths and can
backup/restore under `.explore_artifact_backup/`.

## Commands

```bash
python3 scripts/recover_artifacts.py inventory --root .
python3 scripts/recover_artifacts.py backup --root . --key explore_outputs --path explore_outputs
python3 scripts/recover_artifacts.py restore --root . --key explore_outputs --path explore_outputs --write-checkpoint
```

## When to use

- `resume_campaign` decision=`BLOCKED` with `ARTIFACT_MISSING`
- checkpoint `status=partial` after crash mid-write
- taxonomy code `ARTIFACT_PARTIAL` / `ARTIFACT_MISSING`

## Rules

1. Prefer restore from `.explore_artifact_backup/` over regenerating expensive runs.
2. After restore, write a checkpoint noting recovery.
3. Re-run smoke/verify on restored artifacts — do not trust backup blindly.
4. If no backup exists, regenerate via orchestrate_explore from cursor.
