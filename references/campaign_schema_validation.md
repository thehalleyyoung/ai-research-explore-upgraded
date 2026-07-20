# Campaign Schema Validation

Validate freeze fields before explore:

```bash
python3 scripts/campaign_schema_validate.py --campaign campaign.json
```

Required non-empty fields: current_research, task_family, dataset, benchmark,
evaluation_source, sota_reference, compute_budget.

`novelty_proven: true` is always FAIL (hypothesis only).

Golden fixtures: `evals/fixtures/campaign_schema/`.
