# Orphan run cleanup

Crashed explore loops leave `explore_runs/*` (or similar) directories that no
checkpoint references. `scripts/orphan_run_cleanup.py` scans for orphans.

## Usage

```bash
# default is dry-run
python3 scripts/orphan_run_cleanup.py --root .
python3 scripts/orphan_run_cleanup.py --root . --dry-run
python3 scripts/orphan_run_cleanup.py --root . --apply
python3 scripts/orphan_run_cleanup.py --root . --pattern 'explore_runs/*' --pattern 'tmp_runs/*'
```

## Safety

1. Default mode never deletes (`--dry-run` semantics).
2. Only directories matching patterns and **not** referenced by any checkpoint artifact are orphans.
3. Prefer backup before `--apply` on shared workstations.
4. Taxonomy code `ORPHAN_RUN` may be attached when classifying hygiene failures.

## Resume coupling

Run cleanup after a failed campaign before starting a new freeze, so disk and
naming stay unambiguous.
