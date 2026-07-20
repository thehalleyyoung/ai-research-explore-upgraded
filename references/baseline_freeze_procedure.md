# Baseline Freeze Procedure

## Why

Automated software research must not silently retarget dataset/metric/budget mid-campaign.
Incumbent freeze is procedural; this upgrade adds a fingerprint check.

## Snapshot

After campaign inputs are agreed:

```bash
python3 scripts/baseline_freeze_check.py --root . write-freeze \
  --live campaign.json --out explore_outputs/BASELINE_FREEZE.json
```

Frozen fields: `current_research`, `task_family`, `dataset`, `benchmark`,
`evaluation_source`, `sota_reference`, `compute_budget`.

## Verify (resume / pre-done)

```bash
python3 scripts/baseline_freeze_check.py --root . check
```

FAIL means live `campaign.json` drifted from the freeze snapshot. Either restore
fields or explicitly start a new campaign with a new freeze (do not quietly edit).

## Limits

Does not validate that `current_research` artifacts exist on disk — only that
declared freeze fields remain identical.
