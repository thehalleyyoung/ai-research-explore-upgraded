# Campaign templates

## First run

```bash
cp templates/campaign.default.json campaign.json
# edit REPLACE_* fields
python3 scripts/campaign_schema_validate.py --campaign campaign.json
python3 scripts/anchor_required_gate.py --campaign campaign.json
python3 scripts/baseline_freeze_check.py --root . write-freeze \
  --live campaign.json --out explore_outputs/BASELINE_FREEZE.json
```

Then explore candidates; before done:

```bash
python3 scripts/verify_phase.py --root . --require-smoke --require-claim-ledger
```
