# Usefulness summary — ai-research-explore-upgraded

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

This package is **more useful for automated software research** because it
fail-closes incomplete evidence, installs cleanly, resumes after interrupts, and
**measures** packaging usefulness — without claiming novelty or SOTA.

## Theme outcomes

| Theme | What changed for the user |
|-------|---------------------------|
| T1 Verify | `verify_gate` / `verify_phase` / claim ledger / smoke — cannot say done on empty artifacts |
| T2 Scripts+Evals | Deterministic scripts + `evals/run_harness.py` + scorecard |
| T3 Install UX | Dual-install, uninstall, doctor, post-install smoke, args validation, agent YAML |
| T4 Resume | Checkpoints, resume plans, failure taxonomy, artifact recovery, idempotent re-entry, orchestrate wire-in |
| T5 Metrics | Rollup, usefulness scorecard, budgets, hit-rate, dashboard, scorecard v2 merge |

## Operator recipe (happy path)

```bash
bash install.sh ai-research-explore-upgraded
python3 scripts/doctor.py
python3 scripts/post_install_smoke.py
cp templates/campaign.default.json campaign.json
# edit REPLACE_* …
python3 scripts/campaign_schema_validate.py --campaign campaign.json
python3 scripts/budget_track.py init --root .
python3 scripts/idempotent_reentry.py --root . --phase freeze
# … freeze / explore via orchestrate_explore --write-checkpoint …
python3 scripts/resume_campaign.py --root .   # if interrupted
python3 scripts/idea_hit_rate.py --root . --executed-id … --improved-id …
python3 scripts/metrics_rollup.py --root .
python3 scripts/usefulness_scorecard.py --root . --run-rollup
python3 scripts/metrics_dashboard.py --root . --refresh
python3 scripts/suite_stamp.py --root . --refresh-metrics
python3 scripts/verify_phase.py --root . --require-smoke --require-claim-ledger
```

## Measured signals (local)

| Signal | Where |
|--------|-------|
| Eval pass rate | `evals/review/scorecard.json` |
| Usefulness score 0–100 | `metrics/rollup.json` → `usefulness.usefulness_score` |
| Five dimensions | `metrics/usefulness_scorecard.json` |
| Budget utilization | `metrics/budget.json` + `usage.json` |
| Idea hit-rate | `metrics/idea_hit_rate.json` |
| Human dashboard | `metrics/DASHBOARD.md` |

## Honest non-claims

- Does **not** prove novelty, significance, or global SOTA.
- Does **not** replace human scientific judgment.
- Does **not** guarantee trusted reproduction.
- High usefulness scores mean **packaging discipline**, not research quality.

## Forge evidence

Fifty forge rounds are logged in `USEFULNESS_FORGE.md` and
`forge/usefulness_forge.jsonl`. Prefer those for chronological gap→addition
history; this file is the durable end-state summary.
