# Metrics rollup

Incumbent explore has no measured usefulness rollup. `scripts/metrics_rollup.py`
aggregates harness/scorecard/budget/hit-rate/latency into `metrics/rollup.json`.

## Usage

```bash
python3 scripts/metrics_rollup.py --root .
python3 scripts/metrics_rollup.py --root . --scorecard-json evals/review/scorecard.json
```

## Usefulness score (0–100)

| Component | Weight |
|-----------|--------|
| Eval pass_rate | up to 50 |
| Budget file present | 10 |
| Hit-rate file present | 15 |
| Hit-rate value | up to 15 |
| Latency file present | 10 |

Later rounds fill budget / hit-rate / latency writers. Rollup stays useful with
partial inputs (score reflects what's present).
