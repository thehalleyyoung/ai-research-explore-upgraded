# Pre-Done Verify Checklist

Run this board before any campaign "done" / success language.

## Checklist

1. [ ] `current_research` still frozen (`baseline_freeze_check.py check`)
2. [ ] Required artifacts present (`artifact_completeness.py`)
3. [ ] Comparability substance (`comparability_check.py`)
4. [ ] Smoke status OK if code/run touched (`smoke_gate.py`)
5. [ ] Claim ledger audit (`claim_ledger.py audit`)
6. [ ] Scientific claim audit (`scientific_claim_audit.py`)
7. [ ] Literature contrast if novelty-adjacent (`literature_contrast_gate.py`)
8. [ ] Aggregate false-done gate (`verify_gate.py`)

## One command

```bash
python3 scripts/pre_done_status.py --root .
```

Any FAIL means **not done**. Fix the named gate; do not narrate around it.

## What "done" still does not mean

- Novelty proof
- Global benchmark completeness
- Trusted reproduction success
