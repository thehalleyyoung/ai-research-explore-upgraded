# Shipping metrics into scorecard.json

`scripts/suite_stamp.py` scorecard is now **version 2**: when `metrics/*.json`
exist, they are embedded into `evals/review/scorecard.json`.

## Embedded keys

| Key | Source |
|-----|--------|
| `metrics_rollup` | `metrics/rollup.json` |
| `usefulness_scorecard` | `metrics/usefulness_scorecard.json` |
| `idea_hit_rate` | `metrics/idea_hit_rate.json` |
| `budget` | `metrics/budget.json` |
| `latency` | `metrics/latency.json` |
| `usefulness_score` | rollup.usefulness.usefulness_score |
| `usefulness_overall` | usefulness_scorecard.overall |

## Usage

```bash
python3 scripts/metrics_rollup.py --root .
python3 scripts/usefulness_scorecard.py --root .
python3 scripts/suite_stamp.py --root . --harness-json evals/review/harness.json --refresh-metrics
```

Reviewers can open a single scorecard file for suite results **and** usefulness
metrics instead of hunting the metrics/ directory.
