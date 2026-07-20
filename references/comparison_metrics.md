# COMPARISON metrics section

The upgraded `COMPARISON.md` § Metrics & usefulness (T5) documents measurable
deltas vs incumbent. This reference expands operator expectations.

## Minimum evidence set

| File | Producer |
|------|----------|
| `metrics/budget.json` | `budget_track.py init` |
| `metrics/usage.json` / `latency.json` | `budget_track.py add` |
| `metrics/idea_hit_rate.json` | `idea_hit_rate.py` |
| `metrics/rollup.json` | `metrics_rollup.py` |
| `metrics/usefulness_scorecard.json` | `usefulness_scorecard.py` |

## Reviewer checklist

1. COMPARISON table lists rollup, scorecard, budget, hit-rate.
2. Honest non-claims paragraph remains intact.
3. Commands in COMPARISON are copy-pasteable.
4. Eval `run_comparison_metrics_eval.py` PASS.
