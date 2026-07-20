# Comparison vs incumbent

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

## With this upgrade

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| False-done gate | Artifacts exist ⇒ stop | `verify_gate` / `verify_phase` fail-closed |
| Claim↔evidence | Free-form prose | `CLAIM_LEDGER.json` + audit |
| Comparability | Report file optional substance | Token + fair-comparison checkers |
| Smoke | Policy prose | Executable `smoke_gate` |
| Evals | None | Unified `evals/run_harness.py` + scorecard |
| Campaign schema | Spec markdown | `campaign_schema_validate` goldens |
| Anchor required | Procedural | `anchor_required_gate` fail-closed |
| Install UX | Partial | Dual-install path (T3) |

## With vs without (local fixtures)

- **With gates:** `evals/fixtures/verify_gate/with_gate` → PASS
- **Without gates:** `evals/fixtures/verify_gate/without_gate` → FAIL
- **Missing anchor:** `evals/fixtures/anchor_required/missing_anchor.json` → FAIL
- **Fair comparison drift:** `evals/fixtures/fair_comparison/candidate_bad.json` → FAIL

```bash
python3 evals/run_harness.py
python3 scripts/suite_stamp.py --harness-json path/to/harness.json
```

## Honest non-claims

This upgrade does **not** prove novelty, SOTA, or trusted reproduction. It makes
automated software research **auditable and fail-closed** where the incumbent is
prompt-shaped and untested.
