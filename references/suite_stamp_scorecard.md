# Suite Stamp + Scorecard

```bash
# Live (runs harness)
python3 scripts/suite_stamp.py --root . --suite evals/run_verify_gate_eval.py

# Offline from precomputed harness JSON
python3 scripts/suite_stamp.py --root . --harness-json harness.json --out-dir evals/review
```

Writes `suite_stamp.json` (per-suite decision + sha16) and `scorecard.json` (pass rates).
