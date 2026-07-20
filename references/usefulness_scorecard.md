# Usefulness scorecard

`scripts/usefulness_scorecard.py` turns rollup + package signals into five
dimensions scored 0–1 and an overall mean.

## Dimensions

1. **verification** — eval pass rate
2. **resumability** — checkpoint/resume scripts + procedure docs
3. **install_ux** — install/uninstall/doctor/smoke/validate_args
4. **measurability** — rollup + budget/hit-rate/latency signals
5. **honesty** — COMPARISON non-claims + fair-comparison/claim ledger

## Threshold

`overall >= 0.6` and zero suite failures → PASS.

```bash
python3 scripts/usefulness_scorecard.py --root . --run-rollup
```

Writes `metrics/usefulness_scorecard.json`.
