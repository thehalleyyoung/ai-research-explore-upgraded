# Smoke Validation Policy

`ai-research-explore` should prefer cheap, auditable smoke checks before broader exploratory execution.

## Required Checks

- syntax parse for candidate Python files
- import-resolution style sanity for touched modules
- config path resolution for frozen commands
- constructor surface availability
- forward surface availability
- short-run command verification or explicit planned state

## Reporting

- write a standardized `TRANSPLANT_SMOKE_REPORT.md`
- record per-check status and blockers
- distinguish `planned` from `passed` and `failed`

## Guardrails

- smoke success does not imply trusted correctness
- smoke success does not imply global benchmark validity
- smoke failure should block broader candidate execution when the blocker is structural

## Executable gate

Run after candidate code/config changes and before broader exploratory execution:

```bash
python3 scripts/smoke_gate.py --root .
```

The gate parses `explore_outputs/TRANSPLANT_SMOKE_REPORT.md` for lines shaped like
`check-name: passed|failed|planned|skipped|blocked`. Any `failed` or `blocked`
status fails closed. At least one of syntax / import / short-run signals must
appear. Use `--disallow-planned` when planned-only smoke must not pass.

Wire with `verify_gate.py --require-smoke` at done time.
