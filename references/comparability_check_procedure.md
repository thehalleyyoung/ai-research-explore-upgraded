# Comparability Check Procedure

Run before claiming any candidate lift vs frozen baseline.

## Command

```bash
python3 scripts/comparability_check.py --root . [--require-protocol]
```

## Required substance

`explore_outputs/COMPARABILITY_REPORT.md` must:

1. Be ≥80 characters
2. Mention **baseline**, **metric**, and **split**
3. Optionally (flag) mention protocol/seed/hyperparameter/checkpoint/budget
4. If using lift/SOTA language, still satisfy (1)–(2) or FAIL

## Incomparability disclosure

If conditions differ, say so explicitly using markers such as `incomparable`,
`not comparable`, `different split`, or `different metric`. Disclosure is
recorded in the check JSON; it does not auto-PASS a thin report.

## Agent steps

1. Freeze baseline identity (commit/run/checkpoint) in the report.
2. Name the exact metric and split from the campaign freeze.
3. Note protocol deltas (seed, hparams, budget) when runs differ.
4. Run `comparability_check.py`; on FAIL, fix the report before done.
5. Keep `verify_gate.py` wired — it re-checks substance tokens.

## Limits

Does not prove fairness scientifically; only checks packaging completeness for
automated software research audits.
