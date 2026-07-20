# Failure taxonomy (explore / resume)

Classify failures before resume so agents pick the right recovery path instead of
blindly re-running freeze.

## Taxonomy codes

| Code | Class | Typical signal | Recovery |
|------|-------|----------------|----------|
| `ANCHOR_MISSING` | precondition | no current_research / anchor gate FAIL | obtain durable anchor; do not explore |
| `BASELINE_DRIFT` | freeze | baseline_freeze_check mismatch | re-authorize freeze; rewrite freeze artifacts |
| `SCHEMA_INVALID` | input | campaign/state schema FAIL | fix JSON; re-validate |
| `ARTIFACT_PARTIAL` | explore | checkpoint status=partial; some paths exist | partial artifact recovery |
| `ARTIFACT_MISSING` | explore | resume BLOCKED on missing paths | regenerate or recover from backup |
| `SMOKE_FAIL` | verify | smoke_gate FAIL | fix candidate; do not claim done |
| `CLAIM_UNVERIFIED` | audit | claim_ledger / scientific_claim_audit FAIL | attach evidence or drop claim |
| `FAIR_COMPARE` | compare | fair_comparison_violations FAIL | align eval protocol |
| `BUDGET_EXHAUSTED` | budget | max runs/wall time hit | stop or renegotiate budget |
| `HUMAN_BLOCKED` | checkpoint | human_checkpoint_state required | wait for user |
| `ORPHAN_RUN` | hygiene | run dirs without checkpoint pointer | orphan cleanup |
| `UNKNOWN` | other | unclassified exception | write checkpoint status=failed with raw error |

## Encoding in checkpoints

```json
{
  "status": "failed",
  "failure": {
    "code": "SMOKE_FAIL",
    "taxonomy": "verify",
    "message": "smoke_gate decision=FAIL",
    "retryable": true
  }
}
```

## Resume mapping

| Failure code | resume_campaign expectation |
|--------------|-----------------------------|
| retryable verify/explore codes | BLOCKED until artifact/smoke fixed, then PASS plan |
| ANCHOR_MISSING / HUMAN_BLOCKED | stay BLOCKED; do not auto-continue |
| BASELINE_DRIFT | require explicit freeze intent |
| UNKNOWN | require human inspection of `failure.message` |

## Agent rule

Never collapse all errors into "try again". Pick a taxonomy code, write it into
the checkpoint `failure` object, and select recovery from this table.
