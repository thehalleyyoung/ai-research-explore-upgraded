# Comparison vs incumbent

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

This upgraded skill is for **automated software research** packaging: freeze →
explore → verify with fail-closed gates, dual-install UX, resume, and measured
usefulness. It does **not** prove novelty, SOTA, or trusted reproduction.

## Capability matrix (all themes)

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| False-done gate | Artifacts exist ⇒ stop | `verify_gate` / `verify_phase` fail-closed |
| Claim↔evidence | Free-form prose | `CLAIM_LEDGER.json` + audit |
| Comparability | Report optional | Token + fair-comparison checkers |
| Smoke | Policy prose | Executable `smoke_gate` / `smoke_e2e` |
| Evals | None | Unified `evals/run_harness.py` + scorecard |
| Campaign schema | Spec markdown | `campaign_schema_validate` + goldens |
| Anchor required | Procedural | `anchor_required_gate` fail-closed |
| Dual-install | Partial | `install.sh` + receipt + REQUIRED_REL verify |
| Uninstall | None | `uninstall.sh` look-alike safety |
| Doctor / smoke | None | `doctor.py` + `post_install_smoke.py` |
| Slash args | One-liner | Schema + `validate_args.py` + agent YAML |
| First-run | Tribal | `templates/campaign.default.json` |
| Checkpoints | None | `checkpoint.py` + `campaign_state` schema |
| Resume plan | Guesswork | `resume_campaign.py` PASS/BLOCKED/FAIL |
| Failure taxonomy | Unstructured | `classify_failure.py` + taxonomy table |
| Artifact recovery | Full re-run | `recover_artifacts.py` backup/restore |
| Idempotent re-entry | Clobber risk | `idempotent_reentry.py` SKIP/REFUSE |
| Orchestrate wire | Side scripts | `--resume` / `--write-checkpoint` |
| Orphan cleanup | Manual | `orphan_run_cleanup.py` |
| Metrics rollup | None | `metrics_rollup.py` usefulness_score |
| Usefulness card | None | 5-dimension `usefulness_scorecard.py` |
| Budgets | Prompt-only | `budget_track.py` + `BUDGET_EXHAUSTED` |
| Idea hit-rate | Anecdotal | `idea_hit_rate.py` |
| Dashboard | None | `metrics_dashboard.py` → DASHBOARD.md |
| Scorecard merge | Suites only | scorecard v2 embeds metrics |
| End-state summary | None | `USEFULNESS.md` |

## Install UX (T3)

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| Dual-install | Partial / undocumented | `install.sh` → Claude + Cursor |
| Post-verify | Often absent | REQUIRED_REL + `forge/install_receipt.json` |
| Health doctor | None | `scripts/doctor.py` |
| Post-install smoke | None | `scripts/post_install_smoke.py` |
| Args validation | Prompt-shaped | `scripts/validate_args.py` |
| Uninstall | None | `uninstall.sh` with look-alike safety |
| First-run template | None | `templates/campaign.default.json` |
| Slash examples | One-liner | README + docs + frontmatter hint |
| Destination errors | Cryptic | `DESTINATION_MISSING` / `DESTINATION_MISSING_PARENT` / `DESTINATION_INCOMPLETE` + catalog |

### Missing destination error catalog

| Symptom | Emitter | Remediation |
|---------|---------|-------------|
| Dest missing after install | `DESTINATION_MISSING` | `bash install.sh <name>` |
| Dest incomplete | `DESTINATION_INCOMPLETE` | uninstall → install |
| Doctor dest FAIL | `doctor.py` | fix `--name` or reinstall |
| Wrong-skill uninstall refuse | `uninstall.sh` | correct name or `--force` |

See `references/install_error_catalog.md`.

## Resume (T4)

| Fixture / tool | Path | Expectation |
|----------------|------|-------------|
| With checkpoint | `evals/fixtures/resume/with_checkpoint` | resume PASS/BLOCKED |
| Without checkpoint | `evals/fixtures/resume/without_checkpoint` | FAIL |
| Checkpoint CLI | `scripts/checkpoint.py` | write/read/list |
| Resume plan | `scripts/resume_campaign.py` | actions + blockers |
| Orchestrate flags | `--resume` `--write-checkpoint` | soft-wired |

```bash
python3 evals/run_resume_fixtures_eval.py
python3 scripts/resume_campaign.py --root .
```

## Metrics & usefulness (T5)

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| Metrics rollup | None | `metrics_rollup.py` → `metrics/rollup.json` |
| Usefulness scorecard | None | 5 dimensions via `usefulness_scorecard.py` |
| Latency/cost budget | Prompt-only | `budget_track.py` init/add/check |
| Idea hit-rate | Anecdotal | `idea_hit_rate.py` |
| Dashboard | None | `metrics/DASHBOARD.md` |
| Scorecard merge | Suite-only | Metrics in `evals/review/scorecard.json` v2 |

### How to measure a campaign

```bash
python3 scripts/budget_track.py init --root .
python3 scripts/idea_hit_rate.py --root . --executed-id … --improved-id …
python3 scripts/metrics_rollup.py --root .
python3 scripts/usefulness_scorecard.py --root . --run-rollup
python3 scripts/metrics_dashboard.py --root . --refresh
python3 scripts/suite_stamp.py --root . --refresh-metrics
```

### Metrics fixtures

- **With metrics:** `evals/fixtures/metrics/with_metrics`
- **Without metrics:** `evals/fixtures/metrics/without_metrics`

```bash
python3 evals/run_metrics_fixtures_eval.py
```

### What we still do **not** claim

This upgrade does **not** claim scientific novelty, SOTA, or trusted
reproduction. Metrics measure **packaging usefulness** (gates, resume,
budgets, local hit-rate) only.

## With vs without (local fixtures)

- **With gates:** `evals/fixtures/verify_gate/with_gate` → PASS
- **Without gates:** `evals/fixtures/verify_gate/without_gate` → FAIL
- **Missing anchor:** `evals/fixtures/anchor_required/missing_anchor.json` → FAIL
- **Fair comparison drift:** `evals/fixtures/fair_comparison/candidate_bad.json` → FAIL
- **Resume with/without:** see Resume section
- **Metrics with/without:** see Metrics section

```bash
python3 evals/run_harness.py
python3 scripts/suite_stamp.py --harness-json path/to/harness.json --refresh-metrics
```

## Adopter entrypoints

| Need | Start here |
|------|------------|
| Why upgrade? | `USEFULNESS.md` |
| Install | `bash install.sh` → `doctor.py` → `post_install_smoke.py` |
| First campaign | `templates/campaign.default.json` |
| Interrupted run | `references/resume_procedure.md` |
| Measure usefulness | `references/metrics_rollup.md` + dashboard |
| Full forge history | `USEFULNESS_FORGE.md` |

## Honest non-claims

This upgrade does **not** prove novelty, SOTA, or trusted reproduction. It makes
automated software research **auditable, resumable, installable, and measurable**
where the incumbent is prompt-shaped and untested.
