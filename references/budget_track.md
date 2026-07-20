# Latency / cost budget tracking

`scripts/budget_track.py` keeps `metrics/budget.json` + `metrics/usage.json`
(+ `metrics/latency.json` snapshot) so explore campaigns fail-closed on
`BUDGET_EXHAUSTED` instead of silently overrunning.

## Commands

```bash
python3 scripts/budget_track.py init --root . --max-wall-minutes 60 --max-runs 5
python3 scripts/budget_track.py add --root . --wall-minutes 12 --runs 1 --estimated-usd 1.5 --note "variant-1"
python3 scripts/budget_track.py check --root .
```

## Coupling

- Taxonomy: `BUDGET_EXHAUSTED` in `references/failure_taxonomy.md`
- Rollup reads `metrics/budget.json` and `metrics/latency.json`
- Agents should `check` before starting another executed variant
