# Artifact Completeness Manifest

## Required (fail-closed)

| File | Role |
|------|------|
| `SCIENTIFIC_CHANGELOG.md` | What changed scientifically |
| `COMPARABILITY_REPORT.md` | Fair comparison boundaries |

## Optional (strengthen audits)

| File | Role |
|------|------|
| `TRANSPLANT_SMOKE_REPORT.md` | Smoke statuses |
| `CLAIM_LEDGER.json` | Claim↔evidence |
| `LITERATURE_CONTRAST.md` | Contrast packaging |
| `BASELINE_FREEZE.json` | Freeze fingerprint |
| `VERIFY_GATE_REPORT.json` | Last verify_gate output |
| `campaign_meta.json` | claimed_done and ids |

## Command

```bash
python3 scripts/artifact_completeness.py --root . \
  --require-optional TRANSPLANT_SMOKE_REPORT.md \
  --require-optional CLAIM_LEDGER.json
```

## Agent procedure

1. After write_outputs / manual artifact writes, run completeness.
2. Promote optional files to required via flags for stricter campaigns.
3. Combine with verify_gate before done.
