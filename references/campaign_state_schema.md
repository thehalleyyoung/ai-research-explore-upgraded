# Campaign state JSON schema

`campaign_state.json` is the coarse pointer updated by `checkpoint.py`. Validate
it with `scripts/campaign_state_validate.py` against
`schemas/campaign_state.schema.json`.

## Required fields

`schema_version`, `campaign_id`, `phase`, `status`, `updated_at`

## Phase / status enums

- phase: `init|freeze|explore|verify|audit|done|unknown`
- status: `ok|blocked|failed|partial|idle`

## Fixtures

- `evals/fixtures/campaign_state/good.json` → PASS
- `evals/fixtures/campaign_state/bad_missing_phase.json` → FAIL

```bash
python3 scripts/campaign_state_validate.py --state evals/fixtures/campaign_state/good.json
```
