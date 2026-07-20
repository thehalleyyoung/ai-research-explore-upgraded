# Evals harness

## Run all suites

```bash
python3 evals/run_harness.py
python3 evals/run_harness.py --json-out evals/last_harness.json
```

## Suites

Each `evals/run_*_eval.py` replays fixtures under `evals/fixtures/<name>/`
with expected PASS/FAIL in `expected.json`.

Incumbent `ai-research-explore` ships policies without deterministic evals; this
harness makes upgrade regressions measurable for automated software research.
