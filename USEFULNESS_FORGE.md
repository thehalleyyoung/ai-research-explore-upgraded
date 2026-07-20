# Upgrade forge

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

Query context: automated software research.

### Ask (r1)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent ends campaigns when artifacts exist, without an independent false-done gate. Add a deterministic `verify_gate` that refuses done unless smoke, comparability, claim ledger, and required explore_outputs checks pass — so automated research cannot declare success on prompt theater alone.


## Round 1 — T1-verify (buff)

**Gap:** incumbent stops when explore_outputs exist — no independent false-done gate

**Addition:** Added scripts/verify_gate.py + verify_gate_contract.md + SKILL Verify Gate section + with/without/claimed_done fixtures and evals/run_verify_gate_eval.py

**Chars changed:** 12753 (min 1000)

**Commit:** `53fee62`

### Ask (r2)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent prose can assert gains without a structured claim↔evidence ledger. Add `claim_ledger.py` plus an evidence contract so every scientific claim is tracked as verified/deferred/retracted with citations — fail-closed when unverified claims remain at done time.


## Round 2 — T1-verify (buff)

**Gap:** incumbent narrates gains without structured claim↔evidence ledger

**Addition:** Added scripts/claim_ledger.py + claim_evidence_contract.md + SKILL Claim Ledger section + clean/unverified fixtures and run_claim_ledger_eval.py

**Chars changed:** 10172 (min 1000)

**Commit:** `8b0576d`

### Ask (r3)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent asks for COMPARABILITY_REPORT.md but does not machine-check fair-comparison substance. Add `comparability_check.py` that fails closed when baseline/metric/split/protocol tokens or explicit incomparability disclosures are missing — so automated research cannot claim lifts under mismatched conditions.


## Round 3 — T1-verify (buff)

**Gap:** COMPARABILITY_REPORT exists without machine-checked fair-comparison substance

**Addition:** Added scripts/comparability_check.py + procedure + pass/fail fixtures and SKILL section

**Chars changed:** 5737 (min 1000)

**Commit:** `396a10b`

### Ask (r4)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent smoke-validation-policy.md is advisory prose without an executable gate. Add `smoke_gate.py` that parses TRANSPLANT_SMOKE_REPORT.md status lines and fails closed on failed/missing structural checks before broader runs.


## Round 4 — T1-verify (buff)

**Gap:** smoke-validation-policy is advisory prose without executable fail-closed gate

**Addition:** Added scripts/smoke_gate.py + procedure + wired smoke-validation-policy + fixtures/eval + SKILL section

**Chars changed:** 4994 (min 1000)

**Commit:** `e67e915`

### Ask (r5)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent treats literature contrast as narrative optional. Add `literature_contrast_gate.py` requiring an explicit contrast artifact with cited seeds, overlap notes, and non-novelty disclaimer before any novelty-adjacent language — still without proving novelty.


## Round 5 — T1-verify (buff)

**Gap:** literature contrast is optional narrative; novelty language unconstrained

**Addition:** Added literature_contrast_gate.py + reference procedure + pass/fail fixtures + SKILL section

**Chars changed:** 5560 (min 1000)

**Commit:** `86527b6`

### Ask (r6)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Campaign freeze fields can drift after the fact. Add `baseline_freeze_check.py` that fingerprints frozen current_research/task/dataset/metric fields and fails when live campaign JSON diverges from the freeze snapshot — enabling resume-safe automated research.


## Round 6 — T1-verify (buff)

**Gap:** campaign freeze can drift silently after snapshot

**Addition:** Added baseline_freeze_check.py write-freeze/check + procedure + match/drift fixtures + SKILL

**Chars changed:** 6946 (min 1000)

**Commit:** `dc7396f`

### Ask (r7)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Required explore_outputs files are listed in docs but not enforced as a set. Add `artifact_completeness.py` with a required/optional manifest so automation can fail closed on incomplete campaign bundles before handoff.


## Round 7 — T1-verify (buff)

**Gap:** required explore_outputs files documented but not enforced as a set

**Addition:** Added artifact_completeness.py + manifest + complete/incomplete fixtures + SKILL

**Chars changed:** 4562 (min 1000)

**Commit:** `9a8966c`

### Ask (r8)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Free-form scientific prose can smuggle causal/SOTA claims. Add `scientific_claim_audit.py` plus a checklist reference that scans changelog/summary text for high-risk claim patterns and requires ledger coverage — fail-closed for unaudited claim language.


## Round 8 — T1-verify (buff)

**Gap:** free-form prose can smuggle SOTA/causal/novelty claims without audit

**Addition:** Added scientific_claim_audit.py + checklist + clean/risky fixtures + SKILL

**Chars changed:** 5652 (min 1000)

**Commit:** `99e2bc5`

### Ask (r9)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Agents still need a single pre-done checklist that surfaces which gates passed. Add `references/pre_done_verify.md` plus `scripts/pre_done_status.py` that runs the verify suite and prints a consolidated PASS/FAIL board before any done language.


## Round 9 — T1-verify (buff)

**Gap:** no single pre-done checklist consolidating verify gates

**Addition:** Added pre_done_verify.md + pre_done_status.py suite runner + ready/not_ready fixtures + SKILL

**Chars changed:** 5752 (min 1000)

**Commit:** `dd9bc64`

### Ask (r10)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Verification gates exist as scripts but incumbent orchestration has no verify phase. Add `scripts/verify_phase.py` wrapper (and SKILL/docs) that orchestrate_explore-compatible flows must invoke before closeout, with an eval proving the wrapper chains gates.


## Round 10 — T1-verify (buff)

**Gap:** orchestrate_explore has no independent verify closeout phase

**Addition:** Added verify_phase.py wrapper + run_verify_after_explore.sh + integration docs + fixtures; fixed pre_done ready fixture

**Chars changed:** 6984 (min 1000)

**Commit:** `516d415`

### Ask (r11)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Eval runners are scattered. Add a unified `evals/run_harness.py` that discovers fixture suites, runs them deterministically, and emits a machine-readable summary so upgrades are measurable vs the incumbent's untested prose workflow.


## Round 11 — T2-scripts-evals (buff)

**Gap:** no unified deterministic eval harness — upgrades unmeasurable

**Addition:** Added evals/run_harness.py + README + harness meta-eval + SKILL Eval Harness section

**Chars changed:** 3084 (min 1000)

**Commit:** `d57f180`

### Ask (r12)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Campaign JSON can be malformed while prose still proceeds. Add `scripts/campaign_schema_validate.py` with golden fixtures for valid/invalid freeze schemas so automation fail-closes before expensive explore work.


## Round 12 — T2-scripts-evals (buff)

**Gap:** campaign JSON can be malformed while prose still proceeds

**Addition:** Added campaign_schema_validate.py + golden valid/invalid fixtures + harness meta-eval completion + docs

**Chars changed:** 5894 (min 1000)

**Commit:** `aaf8f9e`

### Ask (r13)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Idea ranking in the incumbent is agent-judged and non-replayable. Add `scripts/idea_rank_replay.py` with a deterministic scoring fixture so ranking outcomes can be regression-tested offline.


## Round 13 — T2-scripts-evals (buff)

**Gap:** idea ranking is agent-judged and non-replayable

**Addition:** Added idea_rank_replay.py deterministic scorer + fixtures + eval + docs

**Chars changed:** 3935 (min 1000)

**Commit:** `1548200`

### Ask (r14)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Source lookup depends on live providers. Add a mock provider fixture + `scripts/source_lookup_mock_test.py` so lookup inventory shape is tested offline without network.


## Round 14 — T2-scripts-evals (buff)

**Gap:** source lookup depends on live providers — untestable offline

**Addition:** Added source_lookup_mock_test.py + fixtures + eval + docs

**Chars changed:** 3386 (min 1000)

**Commit:** `d44ce98`

### Ask (r15)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** write_outputs produces artifacts without schema validation. Add `scripts/write_outputs_schema.py` validating explore_outputs bundle shape with with/without fixtures.


## Round 15 — T2-scripts-evals (buff)

**Gap:** write_outputs artifacts lack schema validation

**Addition:** Added write_outputs_schema.py + with/without fixtures + eval + docs

**Chars changed:** 3153 (min 1000)

**Commit:** `f0d977f`

### Ask (r16)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** No offline end-to-end smoke across verify+schema+harness. Add `scripts/smoke_e2e.py` that runs a fixture campaign through schema→completeness→verify_phase without network.


## Round 16 — T2-scripts-evals (buff)

**Gap:** no offline end-to-end smoke across verify pipeline

**Addition:** Added smoke_e2e.py chaining schema→completeness→verify_phase + ok/bad fixtures + eval + docs

**Chars changed:** 3929 (min 1000)

**Commit:** `8139ce4`

### Ask (r17)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Harness results are ephemeral. Add `scripts/suite_stamp.py` + scorecard JSON so each harness run is stamped with suite versions and a rollup scorecard for measurable upgrade tracking.


## Round 17 — T2-scripts-evals (buff)

**Gap:** harness results ephemeral — no suite stamp/scorecard

**Addition:** Added suite_stamp.py with --harness-json + scorecard outputs + fixtures/eval + docs

**Chars changed:** 6686 (min 1000)

**Commit:** `6aad6d4`

### Ask (r18)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent can proceed without durable current_research. Add fail-closed fixture + `scripts/anchor_required_gate.py` that FAIL when current_research is missing/empty before explore.


## Round 18 — T2-scripts-evals (buff)

**Gap:** can proceed without durable current_research — fail-open

**Addition:** Added anchor_required_gate.py + with/missing/empty fixtures + eval + docs

**Chars changed:** 3413 (min 1000)

**Commit:** `1bdc146`

### Ask (r19)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Fair-comparison violations are advisory. Add `scripts/fair_comparison_violations.py` with fixtures that FAIL on mismatched metric/split/baseline between candidate and freeze.


## Round 19 — T2-scripts-evals (buff)

**Gap:** fair-comparison violations are advisory not fail-closed

**Addition:** Added fair_comparison_violations.py + ok/bad fixtures + eval + docs

**Chars changed:** 3179 (min 1000)

**Commit:** `a4dd2dd`

### Ask (r20)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Document with/without vs incumbent clearly. Expand COMPARISON.md and evals/README with harness usage, fixture map, and honest non-claims so adopters see the upgrade surface.


## Round 20 — T2-scripts-evals (buff)

**Gap:** no clear with/without comparison docs vs incumbent

**Addition:** Expanded COMPARISON.md + evals/README fixture map + README harness pointer + docs eval

**Chars changed:** 3433 (min 1000)

**Commit:** `2438188`

### Ask (r21)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Dual-install exists but post-install verification is thin. Harden install.sh to verify SKILL.md + key scripts in both Claude and Cursor destinations and emit an install receipt.


## Round 21 — T3-install-ux (buff)

**Gap:** dual-install post-verify thin — destinations can be incomplete

**Addition:** Hardened install.sh with REQUIRED_REL verify for both destinations + receipt + docs + eval

**Chars changed:** 4478 (min 1000)

**Commit:** `bd1efcf`

### Ask (r22)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Slash UX is a one-liner. Expand README with concrete `/ai-research-explore-upgraded` argument examples for campaign freeze, verify, and resume-oriented automated research.


## Round 22 — T3-install-ux (buff)

**Gap:** slash UX is a one-liner without concrete arg examples

**Addition:** Expanded README slash examples + slash_invocation_examples.md + docs eval

**Chars changed:** 3312 (min 1000)

**Commit:** `848a710`

### Ask (r23)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Slash args are undocumented in frontmatter. Add args schema + CLI help text in SKILL.md and references/slash_args_schema.md so agents parse freeze/explore/verify/resume/audit intents consistently.


## Round 23 — T3-install-ux (buff)

**Gap:** slash args undocumented in frontmatter / agent metadata

**Addition:** Added SKILL frontmatter argument-hint + slash_args_schema.md + openai.yaml hint + eval

**Chars changed:** 4818 (min 1000)

**Commit:** `6329ea1`

### Ask (r24)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Users cannot tell if install/scripts are healthy. Add `scripts/doctor.py` that checks dual-install destinations, required scripts, and py_compile status without performing installs.


## Round 24 — T3-install-ux (buff)

**Gap:** no install health doctor — broken dual-install silent

**Addition:** Added scripts/doctor.py read-only health check + docs + eval

**Chars changed:** 3822 (min 1000)

**Commit:** `52cb8c9`

### Ask (r25)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** First-run UX is unclear. Add `templates/campaign.default.json` plus first-run procedure in README/SKILL so a new automated research campaign can freeze from a known-good template.


## Round 25 — T3-install-ux (buff)

**Gap:** first-run UX unclear — no default campaign template

**Addition:** Added templates/campaign.default.json + first_run_ux docs + README/SKILL first-run + eval

**Chars changed:** 3444 (min 1000)

**Commit:** `15b5e78`


### Ask (r26)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Dual-install has no safe teardown. Add `uninstall.sh` with dry-run, look-alike safety checks, reinstall checklist, and docs so broken destinations can be cleared before reinstall.

## Round 26 — T3-install-ux (buff)

**Gap:** no safe uninstall/reinstall for dual-install

**Addition:** Added uninstall.sh with dry-run/safety + uninstall_reinstall docs + eval + README/SKILL

**Chars changed:** 8014 (min 1000)

**Commit:** `c129429`


### Ask (r27)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Slash args are accepted without validation. Add `scripts/validate_args.py` that fail-closes empty/thin intents and warns on unknown flags before explore orchestration.

## Round 27 — T3-install-ux (buff)

**Gap:** slash args accepted without validation CLI

**Addition:** Added validate_args.py CLI + docs + eval + SKILL/README wire-in

**Chars changed:** 7671 (min 1000)

**Commit:** `d882b95`


### Ask (r28)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Install verify only checks file presence. Add `post_install_smoke.py` that compiles critical scripts, runs doctor skip-dest, validates args schema, and emits clear missing-destination remediations.

## Round 28 — T3-install-ux (buff)

**Gap:** install verify presence-only; no post-install smoke

**Addition:** Added post_install_smoke.py + docs + eval + install.sh next-step + SKILL/README

**Chars changed:** 7023 (min 1000)

**Commit:** `dee7396`


### Ask (r29)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** COMPARISON omitted install UX and destination failures were cryptic. Add Install UX matrix + `install_error_catalog.md` and coded DESTINATION_* errors with remediations in install.sh.

## Round 29 — T3-install-ux (buff)

**Gap:** COMPARISON lacks install UX; dest errors cryptic

**Addition:** Added COMPARISON Install UX section + install_error_catalog + DESTINATION_* codes in install.sh + eval

**Chars changed:** 5194 (min 1000)

**Commit:** `8221dfc`


### Ask (r30)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Agent YAML was a thin prompt stub. Polish `agents/openai.yaml` with invocation examples, install/uninstall/doctor/smoke pointers, icons, and sync rules so host UIs expose the full T3 install UX.

## Round 30 — T3-install-ux (buff)

**Gap:** agent yaml thin; host UI misses install UX

**Addition:** Polished agents/openai.yaml with install pointers + icons + docs + eval; closed T3

**Chars changed:** 5660 (min 1000)

**Commit:** `3825c52`


### Ask (r31)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Explore loops lose progress on interrupt. Add `scripts/checkpoint.py` with write/read/list, `.explore_checkpoints/`, and `campaign_state.json` mirroring so resume has a durable cursor.

## Round 31 — T4-resume (buff)

**Gap:** no durable checkpoint between explore phases

**Addition:** Added checkpoint.py write/read/list + docs + eval + campaign_state mirror

**Chars changed:** 9832 (min 1000)

**Commit:** `61be3d0`


### Ask (r32)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Checkpoints exist but agents guess next steps. Add plan-only `resume_campaign.py` that checks artifact health and emits blockers/actions for safe re-entry.

## Round 32 — T4-resume (buff)

**Gap:** checkpoints lack plan-only resume entrypoint

**Addition:** Added resume_campaign.py plan-only resume + docs + eval

**Chars changed:** 7337 (min 1000)

**Commit:** `61026d7`


### Ask (r33)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** campaign_state.json was ad hoc. Add JSON schema + validator + good/bad fixtures so resume pointers fail-closed on drift.

## Round 33 — T4-resume (buff)

**Gap:** campaign_state.json has no schema or validator

**Addition:** Added campaign_state schema + validator + fixtures + docs + eval

**Chars changed:** 6742 (min 1000)

**Commit:** `f3ec699`


### Ask (r34)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Resume was a one-liner in slash docs. Add a full SKILL Resume Procedure plus `references/resume_procedure.md` checklist covering locate → plan → drift-check → continue → checkpoint → verify.

## Round 34 — T4-resume (buff)

**Gap:** SKILL lacks end-to-end resume procedure

**Addition:** Added resume_procedure.md + SKILL Resume Procedure section + README + eval

**Chars changed:** 4550 (min 1000)

**Commit:** `6890904`


### Ask (r35)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Failures are unstructured. Add a failure taxonomy reference plus `classify_failure.py` so resume maps errors to recovery paths instead of blind retries.

## Round 35 — T4-resume (buff)

**Gap:** failures unstructured; no recovery taxonomy

**Addition:** Added failure_taxonomy.md + classify_failure.py + eval + SKILL wire-in

**Chars changed:** 6642 (min 1000)

**Commit:** `a8cac21`


### Ask (r36)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Missing artifacts force full re-runs. Add `recover_artifacts.py` inventory/backup/restore with checkpoint rewrite so partial progress can be salvaged.

## Round 36 — T4-resume (buff)

**Gap:** missing artifacts force full re-runs; no recovery

**Addition:** Added recover_artifacts.py inventory/backup/restore + docs + eval

**Chars changed:** 8347 (min 1000)

**Commit:** `501d795`


### Ask (r37)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Agents re-enter completed phases and clobber artifacts. Add `idempotent_reentry.py` that SKIP/REFUSE duplicate or regressive phase work unless `--force`.

## Round 37 — T4-resume (buff)

**Gap:** re-entry clobbers completed phases

**Addition:** Added idempotent_reentry.py SKIP/REFUSE guard + docs + eval

**Chars changed:** 7214 (min 1000)

**Commit:** `0f0750e`


### Ask (r38)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Resume paths are untested offline. Add with/without checkpoint fixtures under evals/fixtures/resume and a dedicated eval so harness proves FAIL vs PASS/BLOCKED.

## Round 38 — T4-resume (buff)

**Gap:** no with/without resume eval fixtures

**Addition:** Added resume with/without fixtures + eval + COMPARISON/SKILL docs

**Chars changed:** 4458 (min 1000)

**Commit:** `40fc5d5`


### Ask (r39)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Crashed runs litter disk without checkpoint links. Add `orphan_run_cleanup.py` dry-run/apply scanner so unreferenced explore_runs can be removed safely.

## Round 39 — T4-resume (buff)

**Gap:** orphan explore runs litter disk without cleanup

**Addition:** Added orphan_run_cleanup.py dry-run/apply + docs + eval

**Chars changed:** 7110 (min 1000)

**Commit:** `8e88732`


### Ask (r40)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Resume tools were side scripts. Wire `--resume` / `--write-checkpoint` / idempotent guards into `orchestrate_explore.py` so the main explore entrypoint participates in checkpoint recovery.

## Round 40 — T4-resume (buff)

**Gap:** orchestrate_explore ignores checkpoint/resume tools

**Addition:** Wired --resume/--write-checkpoint/idempotent guards into orchestrate_explore + docs + eval

**Chars changed:** 7783 (min 1000)

**Commit:** `001fb01`


### Ask (r41)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Usefulness is anecdotal. Add `metrics_rollup.py` that aggregates harness/scorecard into a scored `metrics/rollup.json` so campaigns leave measurable evidence.

## Round 41 — T5-metrics (buff)

**Gap:** no usefulness metrics rollup

**Addition:** Added metrics_rollup.py + docs + eval writing metrics/rollup.json

**Chars changed:** 6784 (min 1000)

**Commit:** `9087707`


### Ask (r42)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Rollup alone is opaque. Add a five-dimension `usefulness_scorecard.py` (verification, resumability, install_ux, measurability, honesty) with a clear PASS threshold.

## Round 42 — T5-metrics (buff)

**Gap:** rollup opaque; no dimensional usefulness scorecard

**Addition:** Added usefulness_scorecard.py five-dimension card + docs + eval

**Chars changed:** 6861 (min 1000)

**Commit:** `846e099`


### Ask (r43)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Campaigns overrun wall time and cost silently. Add `budget_track.py` init/add/check with latency snapshots and BUDGET_EXHAUSTED fail-closed checks.

## Round 43 — T5-metrics (buff)

**Gap:** no latency/cost budget tracking

**Addition:** Added budget_track.py init/add/check + latency snapshot + docs + eval

**Chars changed:** 8269 (min 1000)

**Commit:** `1339fc1`


### Ask (r44)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Idea success is unmeasured. Add `idea_hit_rate.py` computing improved/executed rates into `metrics/idea_hit_rate.json` for rollup consumption.

## Round 44 — T5-metrics (buff)

**Gap:** idea success unmeasured; no hit-rate metric

**Addition:** Added idea_hit_rate.py + docs + eval writing metrics/idea_hit_rate.json

**Chars changed:** 5891 (min 1000)

**Commit:** `3e31eb1`


### Ask (r45)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** COMPARISON lacked a metrics matrix. Add Metrics & usefulness (T5) section with command recipe and explicit non-claims so adopters see measurable upgrade surfaces.

## Round 45 — T5-metrics (buff)

**Gap:** COMPARISON lacks metrics usefulness matrix

**Addition:** Added COMPARISON Metrics T5 section + comparison_metrics docs + eval

**Chars changed:** 3583 (min 1000)

**Commit:** `ff8ffe9`


### Ask (r46)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Metrics scripts lack offline with/without fixtures. Add evals/fixtures/metrics trees and an eval proving rollup score separation.

## Round 46 — T5-metrics (buff)

**Gap:** no with/without metrics eval fixtures

**Addition:** Added metrics with/without fixtures + eval + COMPARISON/SKILL docs

**Chars changed:** 3527 (min 1000)

**Commit:** `c0daf2f`


### Ask (r47)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Metrics JSON is hard to skim. Add `metrics_dashboard.py` rendering `metrics/DASHBOARD.md` plus a committed template for handoff reviews.

## Round 47 — T5-metrics (buff)

**Gap:** no human-readable metrics dashboard

**Addition:** Added metrics_dashboard.py + DASHBOARD template + docs + eval

**Chars changed:** 6972 (min 1000)

**Commit:** `7672f18`


### Ask (r48)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Suite scorecards ignore usefulness metrics. Extend `suite_stamp.py` to embed metrics/*.json into scorecard v2 with usefulness_score fields and `--refresh-metrics`.

## Round 48 — T5-metrics (buff)

**Gap:** scorecard ignores usefulness metrics

**Addition:** Extended suite_stamp scorecard v2 to embed metrics + --refresh-metrics + docs + eval

**Chars changed:** 5733 (min 1000)

**Commit:** `7908b63`


### Ask (r49)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Fifty forge rounds are hard to skim. Add durable `USEFULNESS.md` summarizing theme outcomes, operator recipe, measured signals, and honest non-claims for adopters.

## Round 49 — T5-metrics (buff)

**Gap:** no durable end-state USEFULNESS summary

**Addition:** Added USEFULNESS.md end-state summary + contract docs + README/SKILL links + eval

**Chars changed:** 4690 (min 1000)

**Commit:** `5360db1`


### Ask (r50)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** COMPARISON was fragmented across rounds. Rewrite it as a comprehensive T1–T5 capability matrix with install/resume/metrics fixtures, adopter entrypoints, and honest non-claims — closing the forge.

## Round 50 — T5-metrics (buff)

**Gap:** COMPARISON fragmented; need comprehensive T1–T5 matrix

**Addition:** Rewrote COMPARISON.md as full T1–T5 matrix + fixtures + entrypoints + eval; closed forge

**Chars changed:** 9744 (min 1000)

**Commit:** `dfe4dbe`

