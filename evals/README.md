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

## Fixture map (with/without)

| Suite | PASS fixture | FAIL fixture |
|-------|--------------|--------------|
| verify_gate | fixtures/verify_gate/with_gate | without_gate, claimed_done_fail |
| claim_ledger | claim_ledger/clean | unverified |
| campaign_schema | campaign_schema/valid | invalid_missing, invalid_novelty |
| anchor_required | with_anchor | missing_anchor, empty_anchor |
| fair_comparison | candidate_ok | candidate_bad |
| smoke_e2e | smoke_e2e/ok | smoke_e2e/bad |

## Vs incumbent

Incumbent ships policies without deterministic evals. This harness is the
measurable upgrade surface for automated software research workflows.
