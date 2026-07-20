# Comparison vs incumbent

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

## With this upgrade

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| False-done gate | Artifacts exist ⇒ stop | `verify_gate` / `verify_phase` fail-closed |
| Claim↔evidence | Free-form prose | `CLAIM_LEDGER.json` + audit |
| Comparability | Report file optional substance | Token + fair-comparison checkers |
| Smoke | Policy prose | Executable `smoke_gate` |
| Evals | None | Unified `evals/run_harness.py` + scorecard |
| Campaign schema | Spec markdown | `campaign_schema_validate` goldens |
| Anchor required | Procedural | `anchor_required_gate` fail-closed |
| Install UX | Partial | Dual-install path (T3) |

## With vs without (local fixtures)

- **With gates:** `evals/fixtures/verify_gate/with_gate` → PASS
- **Without gates:** `evals/fixtures/verify_gate/without_gate` → FAIL
- **Missing anchor:** `evals/fixtures/anchor_required/missing_anchor.json` → FAIL
- **Fair comparison drift:** `evals/fixtures/fair_comparison/candidate_bad.json` → FAIL

```bash
python3 evals/run_harness.py
python3 scripts/suite_stamp.py --harness-json path/to/harness.json
```

## Honest non-claims

This upgrade does **not** prove novelty, SOTA, or trusted reproduction. It makes
automated software research **auditable and fail-closed** where the incumbent is
prompt-shaped and untested.

## Install UX (T3)

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| Dual-install | Partial / undocumented | `install.sh` → Claude + Cursor |
| Post-verify | Often absent | REQUIRED_REL check + `forge/install_receipt.json` |
| Health doctor | None | `scripts/doctor.py` |
| Post-install smoke | None | `scripts/post_install_smoke.py` |
| Args validation | Prompt-shaped | `scripts/validate_args.py` |
| Uninstall | None | `uninstall.sh` with look-alike safety |
| First-run template | None | `templates/campaign.default.json` |
| Slash examples | One-liner | README + `slash_invocation_examples.md` + frontmatter hint |

### Missing destination error catalog

| Symptom | Emitter | Remediation |
|---------|---------|-------------|
| Claude/Cursor dest missing after install | `install.sh` verify / smoke | Re-run `bash install.sh <name>` |
| Dest incomplete (no SKILL.md) | `install.sh` `MISSING in …` | Uninstall then install; check disk perms on `~/.claude/skills` |
| Doctor dest FAIL | `doctor.py` | `uninstall.sh` then `install.sh`; confirm `--name` |
| Smoke dest message | `post_install_smoke.py` | Explicit `Run: bash install.sh <name>` in JSON `message` |
| Wrong-skill uninstall refuse | `uninstall.sh` | Fix `--name` or use `--force` only if intentional |

### Agent checklist after install

1. `python3 scripts/doctor.py`
2. `python3 scripts/post_install_smoke.py` (or `--skip-dest` in CI)
3. `python3 scripts/validate_args.py --schema`
4. Only then copy `templates/campaign.default.json` and freeze

Incumbent leaves these as tribal knowledge; upgraded packages them as executable gates.

## Resume fixtures (T4)

- **With checkpoint:** `evals/fixtures/resume/with_checkpoint` → `resume_campaign` PASS/BLOCKED
- **Without checkpoint:** `evals/fixtures/resume/without_checkpoint` → FAIL

```bash
python3 evals/run_resume_fixtures_eval.py
```

## Metrics & usefulness (T5)

| Capability | Incumbent | Upgraded |
|------------|-----------|----------|
| Metrics rollup | None | `scripts/metrics_rollup.py` → `metrics/rollup.json` |
| Usefulness scorecard | None | 5 dimensions via `usefulness_scorecard.py` |
| Latency/cost budget | Prompt-only | `budget_track.py` init/add/check + `BUDGET_EXHAUSTED` |
| Idea hit-rate | Anecdotal | `idea_hit_rate.py` (improved/executed) |
| Dashboard | None | `metrics/DASHBOARD.md` (later round) |
| Scorecard merge | Suite-only | Metrics shipped into `evals/review/scorecard.json` |

### How to measure a campaign

```bash
python3 scripts/budget_track.py init --root .
# … explore …
python3 scripts/idea_hit_rate.py --root . --executed-id … --improved-id …
python3 scripts/metrics_rollup.py --root .
python3 scripts/usefulness_scorecard.py --root . --run-rollup
```

### What we still do **not** claim

Metrics here measure **packaging usefulness** (gates, resume, budgets, local
hit-rate) — not scientific novelty, SOTA, or trusted reproduction. A high
usefulness_score can coexist with a scientifically null result.

### Metrics fixtures

- **With metrics:** `evals/fixtures/metrics/with_metrics`
- **Without metrics:** `evals/fixtures/metrics/without_metrics`

```bash
python3 evals/run_metrics_fixtures_eval.py
```
