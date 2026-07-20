# Slash Args Schema

## Skill frontmatter

- `name`: `ai-research-explore-upgraded`
- `argument-hint`: `[freeze|explore|verify|resume|audit] [campaign fields or flags]`

## Intent grammar (informal)

```
/ai-research-explore-upgraded <intent> [key=value ...] [free text]
```

### freeze

Required keys (or ask): `current_research`, `task_family`, `dataset`, `benchmark`,
`evaluation_source`, `sota_reference`, `compute_budget`.

Then: `campaign_schema_validate` → `baseline_freeze_check write-freeze`.

### explore

Requires freeze intact. Run orchestrate/write_outputs; never set claimed_done.

### verify

Run `verify_phase.py` with optional `--require-smoke --require-claim-ledger`.
Exit 1 ⇒ not done.

### resume

`baseline_freeze_check check` must PASS, then continue explore/verify.

### audit

`claim_ledger.py audit` + `scientific_claim_audit.py`; expand ledger or rewrite prose.

## Non-args

Do not accept `novelty_proven=true`. Novelty remains hypothesis-only.
