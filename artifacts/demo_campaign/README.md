# Demo campaign artifact — automated software research packaging

Built with `ai-research-explore-upgraded` to prove the skill can produce an
auditable candidate-explore pack (not a novelty claim).

## What this artifact is

A frozen mini-campaign with:

- `campaign.json` — task/dataset/benchmark/budget freeze
- `CLAIM_LEDGER.json` — claim↔evidence bindings
- `explore_outputs/COMPARABILITY_REPORT.md` — comparison boundaries
- `explore_outputs/SCIENTIFIC_CHANGELOG.md` — candidate-only change log
- `verify_report.json` — output of `scripts/verify_phase.py` style checks

## How it was generated

```bash
cp templates/campaign.default.json artifacts/demo_campaign/campaign.json
# filled REPLACE_* fields for a toy image-cls campaign
python3 scripts/campaign_schema_validate.py --campaign artifacts/demo_campaign/campaign.json
python3 scripts/claim_ledger.py --root artifacts/demo_campaign init
python3 scripts/verify_gate.py --root artifacts/demo_campaign --json
```

Path: `artifacts/demo_campaign/` (this tree).
