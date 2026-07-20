# Orchestrate ↔ resume wire-in

`scripts/orchestrate_explore.py` now soft-wires T4 resume tools:

| Flag | Behavior |
|------|----------|
| (default) | Runs `idempotent_reentry` for phase `explore` unless `--skip-idempotent-check` |
| `--resume` | Loads `resume_campaign` plan; FAIL exits before explore if no checkpoint |
| `--checkpoint-id` | Selects checkpoint for `--resume` |
| `--write-checkpoint` | Writes explore checkpoint after payload build |
| `--force-phase-reentry` | Passes `--force` to idempotent guard |
| `--skip-idempotent-check` | Disables guard (compat / tests) |

## Payload additions

- `resume_plan` — plan from `resume_campaign` (empty unless `--resume`)
- `idempotent_gate` — guard result
- `checkpoint_result` — write result when `--write-checkpoint`

## Agent procedure

1. On user `resume`: `orchestrate_explore.py … --resume [--checkpoint-id ID]`
2. Let SKIP/REFUSE from idempotent guard stop duplicate work.
3. Prefer `--write-checkpoint` at successful explore closeout.
4. Still require `verify_phase` before done language.

## Soft dependency

Helpers no-op gracefully if checkpoint scripts are absent (SKIP/PASS reasons), so
legacy trees without T4 scripts do not hard-crash — but this upgraded package
ships the scripts.
