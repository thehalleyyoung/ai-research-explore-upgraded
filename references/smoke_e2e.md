# Offline Smoke E2E

```bash
python3 scripts/smoke_e2e.py --root path/to/fixture
```

Chains: campaign_schema_validate → write_outputs_schema → artifact_completeness → verify_phase.
No network. Fail-closed on any step FAIL.
