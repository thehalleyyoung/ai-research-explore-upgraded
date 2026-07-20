# Metrics dashboard

`scripts/metrics_dashboard.py` renders a markdown dashboard from rollup +
scorecard for humans reviewing a campaign.

## Usage

```bash
python3 scripts/metrics_dashboard.py --root . --refresh
# writes metrics/DASHBOARD.md
```

Template (committed): `references/metrics_dashboard_template.md`.

## Agent use

After explore/verify, refresh the dashboard and attach `metrics/DASHBOARD.md` in
handoff notes. Do not treat dashboard scores as scientific significance.
