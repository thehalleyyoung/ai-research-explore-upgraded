---
name: ai-research-explore-upgraded
description: Rigor Explore compatible skill for candidate-only automated software research on current_research with verify gates, claim ledgers, eval harnesses, and dual-install UX. Use when freezing campaigns, exploring candidates into explore_outputs, or verifying before done. Do not use for novelty proof, trusted reproduction, or README-first reproduction.
argument-hint: "[freeze|explore|verify|resume|audit] [campaign fields or flags]"
metadata:
  openclaw:
    emoji: "🔬"
    requires:
      bins: ["python3", "bash"]
compatibility: Requires python3 for verify/eval scripts; dual-install via install.sh
---

# ai-research-explore

## Purpose

Use this as the Rigor Explore compatible skill slug after the researcher
explicitly authorizes candidate-only work on top of a durable
`current_research` anchor. The installed slug remains `ai-research-explore` for
compatibility. Rigor Explore is for meaningful and potentially novel deep
learning research candidates while preserving scientific rigor, comparability,
reproducibility, and auditable collaboration. Novelty and significance remain
hypotheses before literature contrast, ablation evidence, and fair comparison.
The skill does not promise autonomous discovery, global benchmark completeness,
novelty proof, or trusted reproduction success.

Start from the shared operating principles in
`../../references/agent-operating-principles.md`, then load
`../../references/research-rigor-principles.md` for research claims and
`../../references/deep-learning-experiment-principles.md` when experiment
details affect comparability or reproducibility.

## Fit

Use this skill only when the request has both:

- Explicit exploration authorization such as candidate-only work, isolated
  branch or worktree, sweep, several variants, or exploratory ranking.
- A durable `current_research` context such as a branch, commit, checkpoint,
  run record, or already-trained local model state.

Keep narrow code-only requests on `explore-code`. Keep narrow run-only requests
on `explore-run`. Keep passive repository analysis on `analyze-project`. Keep
README-first reproduction on `ai-research-reproduction`.

## Research Rhythm

Use a two-loop rhythm:

- Outer loop: understand the repository, freeze task/dataset/evaluation/budget,
  preserve user ideas, map sources, gate ideas, and decide whether the next
  experiment is worth running.
- Inner loop: make one bounded candidate change or run, smoke-check it, collect
  evidence, rank it against the current anchor, and either stop or return to the
  outer loop with the new evidence.

This rhythm is a guide, not a rigid autonomous loop. Stop at explicit blockers,
unclear scientific meaning, exhausted budget, missing anchor/evaluation, or a
human checkpoint.

## Workflow

1. Confirm `current_research` and explicit explore-lane authorization.
2. Accept either legacy `variant_spec` or higher-level `research_campaign`.
3. In campaign mode, freeze the task, dataset, benchmark, evaluation source,
   SOTA reference, and budget before candidate work.
4. Build only the repo-understanding artifacts needed for the current campaign,
   usually through `analyze-project`.
5. Run bounded, cache-first source lookup when source support matters; prefer
   local curated literature such as Zotero if available, then seed sources,
   repo-local locators, public locators, or optional web lookup. Treat lookup as
   source resolution, not an open-ended literature search.
6. Preserve researcher-provided ideas, optionally add a small bounded set of
   single-variable seed ideas, and rank ideas with explicit gates and score
   breakdowns.
7. Prefer one clear candidate at a time. Use `explore-code` for bounded code
   adaptation and `explore-run` for short-cycle trials or sweeps.
8. Use `minimal-run-and-audit` or `run-train` only when the exploratory plan
   requires real execution evidence.
9. Write candidate-only outputs to `analysis_outputs/`, `sources/`, and
   `explore_outputs/` as appropriate; never present exploratory gains as trusted
   reproduction success. Include `SCIENTIFIC_CHANGELOG.md` and
   `COMPARABILITY_REPORT.md` for candidate scientific meaning and comparison
   boundaries.

## Ranking and Evidence

- Before execution, prioritize candidates by expected gain, cost, success
  likelihood, patch surface, dependency drag, evaluation risk, and rollback
  ease.
- After execution, rank by real evidence first: command status, observed
  metrics, artifacts, changed paths, smoke results, and reproducibility notes.
- Keep researcher-provided `evaluation_source` and `sota_reference` frozen for
  the campaign; do not claim they are globally complete.
- If the top ideas are too close or the implementation cannot be decomposed into
  auditable units, stop for a checkpoint instead of silently choosing.

## Campaign Inputs

`research_campaign` is preferred for Rigor Explore campaigns, but it should
stay minimal. The durable core is:

- `current_research`
- `task_family`
- `dataset`
- `benchmark`
- `evaluation_source`
- `sota_reference`
- `compute_budget`

Use `candidate_ideas`, `variant_spec`, `research_lookup`, `idea_policy`,
`idea_generation`, `source_constraints`, `feasibility_policy`, `baseline_gate`,
and `execution_policy` as optional guidance, not as fields the agent must fill
for every campaign. See `references/research-campaign-spec.md` for the advanced
schema and artifact expectations.

## Reference Loading

- Load `references/ai-research-explore-policy.md` for lane safety and candidate
  semantics.
- Load `references/research-campaign-spec.md` only when a campaign file is
  present or the user asks for Rigor Explore campaign governance.
- Load `../../references/explore-variant-spec.md` for run-level variant matrix
  details.
- Load `../../references/research-rigor-principles.md` before making novelty,
  contribution, SOTA, or comparability statements.
- Load `../../references/deep-learning-experiment-principles.md` when training,
  evaluation, baseline, ablation, metric, checkpoint, or dataset details matter.
- Use `scripts/orchestrate_explore.py` and `scripts/write_outputs.py` for the
  existing deterministic artifact workflow.
- Load `references/verify_gate_contract.md` before claiming campaign done; run
  `scripts/verify_gate.py` as an independent false-done check.

## Verify Gate (before done)

Do not treat the presence of `explore_outputs/` as success. Before any done,
success, or SOTA language:

1. Ensure `SCIENTIFIC_CHANGELOG.md` and `COMPARABILITY_REPORT.md` are non-empty
   and the comparability report names baseline, metric, and split.
2. When code or runs were touched, attach `TRANSPLANT_SMOKE_REPORT.md` and pass
   `--require-smoke`.
3. Keep claims in `CLAIM_LEDGER.json` at `verified`, `retracted`, or `deferred`
   before tightening with `--require-claim-ledger`.
4. Run:

```bash
python3 scripts/verify_gate.py --root . --require-smoke --require-claim-ledger
```

5. Exit code `1` or `"decision": "FAIL"` means the campaign is **not done**.
   Fix artifacts; do not narrate around the gate.

Proof fixtures live under `evals/fixtures/verify_gate/` (with/without/claimed
done fail). Run `python3 evals/run_verify_gate_eval.py` to replay PASS/FAIL
expectations. This gate does not prove novelty; it only blocks incomplete
evidence packaging before automated software research closes a campaign.


## Claim Ledger

Track every scientific claim in `explore_outputs/CLAIM_LEDGER.json` per
`references/claim_evidence_contract.md`. Prefer atomic claims. Before done:

```bash
python3 scripts/claim_ledger.py audit --root .
python3 scripts/verify_gate.py --root . --require-claim-ledger
```

Statuses allowed at done: `verified`, `retracted`, `deferred`. `verified` requires
non-empty evidence. Replay fixtures: `python3 evals/run_claim_ledger_eval.py`.


## Comparability Check

Before any lift language, run:

```bash
python3 scripts/comparability_check.py --root . --require-protocol
```

See `references/comparability_check_procedure.md`. Fixtures:
`python3 evals/run_comparability_check_eval.py`.

## Smoke Gate

After code/config transplants, write `TRANSPLANT_SMOKE_REPORT.md` and run
`python3 scripts/smoke_gate.py --root .` before broader execution. See
`references/smoke_gate_procedure.md` and the executable section of
`references/smoke-validation-policy.md`. Eval: `python3 evals/run_smoke_gate_eval.py`.

## Literature Contrast Gate

Before novelty-adjacent language, write `explore_outputs/LITERATURE_CONTRAST.md`
and run `python3 scripts/literature_contrast_gate.py --root .`. See
`references/literature_contrast_gate.md`. This is packaging verification, not
novelty proof. Eval: `python3 evals/run_literature_contrast_eval.py`.

## Baseline Freeze Check

After agreeing campaign inputs, snapshot with
`python3 scripts/baseline_freeze_check.py --root . write-freeze`. On resume and
before done, `... check` must PASS. See `references/baseline_freeze_procedure.md`.
Eval: `python3 evals/run_baseline_freeze_eval.py`.

## Artifact Completeness

Ensure required `explore_outputs/` files exist via
`python3 scripts/artifact_completeness.py --root .`. Manifest:
`references/artifact_completeness_manifest.md`. Eval:
`python3 evals/run_artifact_completeness_eval.py`.

## Scientific Claim Audit

Scan changelog/summary for SOTA/causal/global/novelty patterns with
`python3 scripts/scientific_claim_audit.py --root .`. Checklist:
`references/scientific_claim_checklist.md`. Eval:
`python3 evals/run_scientific_claim_audit_eval.py`.

## Pre-Done Checklist

Before done language, run the consolidated board:

```bash
python3 scripts/pre_done_status.py --root .
```

Human checklist: `references/pre_done_verify.md`. Eval:
`python3 evals/run_pre_done_status_eval.py`.

## Verify Phase (orchestrator closeout)

After `write_outputs` / artifact writes, run the verify phase before closeout:

```bash
python3 scripts/verify_phase.py --root . --require-smoke --require-claim-ledger
# or
bash scripts/run_verify_after_explore.sh .
```

Integration notes: `references/verify_phase_integration.md`. Keep
`orchestrate_explore.py` for planning/execution; append verify_phase as the
independent closeout gate. Eval: `python3 evals/run_verify_phase_eval.py`.

## Campaign Schema Validation

Before explore work: `python3 scripts/campaign_schema_validate.py --campaign campaign.json`.
See `references/campaign_schema_validation.md`. Eval: `python3 evals/run_campaign_schema_eval.py`.

## Idea Rank Replay

Offline deterministic ranking for fixtures:
`python3 scripts/idea_rank_replay.py --ideas-json ideas.json --expect-top <id>`.
See `references/idea_rank_replay.md`. Eval: `python3 evals/run_idea_rank_replay_eval.py`.

## Source Lookup Mock Tests

`python3 scripts/source_lookup_mock_test.py --seed seed.json` — offline inventory shape. See `references/source_lookup_mock.md`. Eval: `python3 evals/run_source_lookup_mock_eval.py`.

## Write Outputs Schema

`python3 scripts/write_outputs_schema.py --root .` after writes. See `references/write_outputs_schema.md`. Eval: `python3 evals/run_write_outputs_schema_eval.py`.

## Offline Smoke E2E

`python3 scripts/smoke_e2e.py --root <fixture>` chains schema→completeness→verify_phase. See `references/smoke_e2e.md`. Eval: `python3 evals/run_smoke_e2e_eval.py`.

## Suite Stamp + Scorecard

`python3 scripts/suite_stamp.py` writes `evals/review/suite_stamp.json` and `scorecard.json`. See `references/suite_stamp_scorecard.md`. Eval: `python3 evals/run_suite_stamp_eval.py`.

## Anchor Required Gate

Fail-closed without durable `current_research`: `python3 scripts/anchor_required_gate.py --campaign campaign.json`. See `references/anchor_required_gate.md`. Eval: `python3 evals/run_anchor_required_eval.py`.

## Fair Comparison Violations

`python3 scripts/fair_comparison_violations.py --freeze ... --candidate ...` fails on metric/split/baseline/dataset drift. See `references/fair_comparison_violations.md`. Eval: `python3 evals/run_fair_comparison_eval.py`.

## Comparison Docs

See `COMPARISON.md` for with/without vs incumbent and `evals/README.md` for the fixture map. Run `python3 evals/run_harness.py` to replay.

## Dual-Install Verification

Use `bash install.sh ai-research-explore-upgraded` — verifies SKILL.md and key scripts in both Claude and Cursor destinations. See `references/dual_install_verify.md`.

## Slash Invocation

Prefer `/ai-research-explore-upgraded ...` examples in `README.md` and `references/slash_invocation_examples.md` for freeze/explore/verify/resume/audit.

## Slash Args Schema

Natural-language slash args map to intents:

| Intent | Trigger words | Primary action |
|--------|---------------|----------------|
| freeze | freeze, campaign | Write/validate campaign.json + baseline freeze |
| explore | explore, candidate | Orchestrate explore → write_outputs |
| verify | verify, pre-done | `verify_phase.py` / `pre_done_status.py` |
| resume | resume, continue | `baseline_freeze_check` then continue |
| audit | audit, claims | `claim_ledger` + `scientific_claim_audit` |

CLI help (scripts):

```bash
python3 scripts/verify_gate.py --help
python3 scripts/verify_phase.py --help
python3 scripts/campaign_schema_validate.py --help
python3 scripts/doctor.py --help
```

Full schema: `references/slash_args_schema.md`.

## Doctor

Run `python3 scripts/doctor.py` after install to verify package scripts and dual-install destinations. See `references/doctor.md`.

## First-Run Campaign Template

Copy `templates/campaign.default.json` to `campaign.json`, replace `REPLACE_*` fields, validate, freeze, then explore. See `references/first_run_ux.md` and `templates/README.md`.

## Uninstall / Reinstall

Safe teardown of dual-install destinations:

```bash
bash uninstall.sh ai-research-explore-upgraded --dry-run
bash uninstall.sh ai-research-explore-upgraded
bash install.sh ai-research-explore-upgraded
python3 scripts/doctor.py
```

Refuses to delete destinations that do not look like this skill unless `--force`.
See `references/uninstall_reinstall.md`.

## Args Validation CLI

Validate slash tails before orchestration:

```bash
python3 scripts/validate_args.py freeze current_research=commit:abc task_family=image-cls dataset=cifar10
python3 scripts/validate_args.py --schema
```

Empty or thin args FAIL closed. See `references/validate_args.md`.

## Post-Install Smoke

After `install.sh` (and after uninstall→reinstall), run:

```bash
python3 scripts/post_install_smoke.py
python3 scripts/post_install_smoke.py --skip-dest   # package CI
```

Missing destinations emit explicit remediations. See `references/post_install_smoke.md`.

## Install Error Catalog

Missing or incomplete dual-install destinations use codes `DESTINATION_MISSING`,
`DESTINATION_MISSING_PARENT`, and `DESTINATION_INCOMPLETE`. See
`references/install_error_catalog.md` and `COMPARISON.md` § Install UX (T3).

## Agent YAML

Host metadata lives in `agents/openai.yaml` (argument_hint, invocation_examples,
install script pointers, icons). Keep it synced with SKILL frontmatter. See
`references/agent_yaml_polish.md`.

## Checkpoints

Persist explore progress between phases:

```bash
python3 scripts/checkpoint.py write --root . --campaign-id ID --phase explore --status partial
python3 scripts/checkpoint.py read --root .
```

Writes `.explore_checkpoints/*.json` and updates `campaign_state.json`. See
`references/checkpoint.md`.

## Resume Campaign

Plan-only resume from latest checkpoint:

```bash
python3 scripts/resume_campaign.py --root .
```

Returns PASS / BLOCKED / FAIL with `actions` and `blockers`. See
`references/resume_campaign.md`.

## Campaign State Schema

Validate the resume pointer:

```bash
python3 scripts/campaign_state_validate.py --state campaign_state.json
```

Schema: `schemas/campaign_state.schema.json`. Docs: `references/campaign_state_schema.md`.

## Resume Procedure

When a campaign is interrupted or the user says `resume` / `continue`:

1. **Locate** — `python3 scripts/checkpoint.py list|read --root .` and validate
   `campaign_state.json` via `campaign_state_validate.py`.
2. **Plan** — `python3 scripts/resume_campaign.py --root .` and honor PASS vs BLOCKED.
3. **Drift-check** — `baseline_freeze_check` before continuing explore/verify.
4. **Continue** — resume from `cursor` for the checkpoint `phase` (freeze → explore →
   verify → audit). Use `orchestrate_explore` only after freeze is sound.
5. **Checkpoint** — write a new checkpoint at each phase boundary and on interrupt.
6. **Verify** — resume never authorizes done language; still require `verify_phase`.

Full operator checklist: `references/resume_procedure.md`.
Related: `references/checkpoint.md`, `references/resume_campaign.md`,
`references/campaign_state_schema.md`.

## Failure Taxonomy

Classify errors before resume:

```bash
python3 scripts/classify_failure.py --message "smoke_gate decision=FAIL"
python3 scripts/classify_failure.py --list
```

Write `failure.code` into checkpoints. See `references/failure_taxonomy.md`.

## Partial Artifact Recovery

```bash
python3 scripts/recover_artifacts.py inventory --root .
python3 scripts/recover_artifacts.py backup --root . --key explore_outputs --path explore_outputs
python3 scripts/recover_artifacts.py restore --root . --key explore_outputs --path explore_outputs --write-checkpoint
```

See `references/partial_artifact_recovery.md`.

## Idempotent Re-Entry

Before starting a phase:

```bash
python3 scripts/idempotent_reentry.py --root . --phase explore
```

`SKIP` if already ok; `REFUSE` on phase regression. See `references/idempotent_reentry.md`.

## Resume Fixtures

Offline with/without checkpoint trees:

- `evals/fixtures/resume/with_checkpoint` → resume plan available
- `evals/fixtures/resume/without_checkpoint` → FAIL (no checkpoint)

See `references/resume_fixtures.md`.

## Orphan Run Cleanup

```bash
python3 scripts/orphan_run_cleanup.py --root .          # dry-run
python3 scripts/orphan_run_cleanup.py --root . --apply  # delete orphans
```

See `references/orphan_run_cleanup.md`.

## Metrics Rollup

```bash
python3 scripts/metrics_rollup.py --root .
```

Writes `metrics/rollup.json` with usefulness_score. See `references/metrics_rollup.md`.

## Usefulness Scorecard

```bash
python3 scripts/usefulness_scorecard.py --root . --run-rollup
```

Five-dimension scorecard → `metrics/usefulness_scorecard.json`. See
`references/usefulness_scorecard.md`.

## Budget / Latency Tracking

```bash
python3 scripts/budget_track.py init --root .
python3 scripts/budget_track.py add --root . --wall-minutes 5 --runs 1
python3 scripts/budget_track.py check --root .
```

See `references/budget_track.md`.

## Idea Hit-Rate

```bash
python3 scripts/idea_hit_rate.py --root . --executed-id idea-1 --improved-id idea-1
```

Writes `metrics/idea_hit_rate.json`. See `references/idea_hit_rate.md`.

## Comparison Metrics

See `COMPARISON.md` § Metrics & usefulness (T5) and `references/comparison_metrics.md`
for measured deltas vs incumbent.

## Metrics Fixtures

- `evals/fixtures/metrics/with_metrics` — populated budget/hit-rate/latency
- `evals/fixtures/metrics/without_metrics` — empty baseline

See `references/metrics_fixtures.md`.

## Metrics Dashboard

```bash
python3 scripts/metrics_dashboard.py --root . --refresh
```

Writes `metrics/DASHBOARD.md`. Template: `references/metrics_dashboard_template.md`.

## Suite Stamp Metrics Merge

`suite_stamp.py` scorecard v2 embeds `metrics/*.json` and surfaces
`usefulness_score` / `usefulness_overall`. Use `--refresh-metrics` to rebuild
rollup+scorecard before stamping. See `references/scorecard_metrics_merge.md`.

## Usefulness Summary

End-state adopter summary: `USEFULNESS.md` (themes, recipe, signals, non-claims).
Contract: `references/usefulness_summary.md`.

## Comprehensive Comparison

Full T1–T5 matrix lives in `COMPARISON.md`. Contract:
`references/comparison_comprehensive.md`. Pair with `USEFULNESS.md` for narrative.
