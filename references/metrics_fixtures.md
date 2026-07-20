# Metrics eval fixtures (with / without)

| Fixture | Path | Expectation |
|---------|------|-------------|
| With metrics | `evals/fixtures/metrics/with_metrics` | rollup sees budget+hit-rate+latency; higher usefulness_score |
| Without metrics | `evals/fixtures/metrics/without_metrics` | rollup runs; measurability signals false/low |

```bash
python3 scripts/metrics_rollup.py --root evals/fixtures/metrics/with_metrics
python3 scripts/metrics_rollup.py --root evals/fixtures/metrics/without_metrics
python3 evals/run_metrics_fixtures_eval.py
```

These fixtures prove metrics tooling offline without a live campaign.
