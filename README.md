# ai-research-explore-upgraded

Upgraded fork of `lllllllama/rigorpilot-skills@ai-research-explore` for **automated
software research** with verification gates, deterministic evals, and dual-install UX.

Does **not** prove novelty or SOTA — it fail-closes incomplete evidence packaging.

## Install (Claude + Cursor)

```bash
git clone <repo-url>
cd ai-research-explore-upgraded
bash install.sh ai-research-explore-upgraded
```

Both destinations are verified (`SKILL.md`, verify scripts, harness). See
`references/dual_install_verify.md`.


## Uninstall / reinstall

```bash
bash uninstall.sh ai-research-explore-upgraded --dry-run
bash uninstall.sh ai-research-explore-upgraded
bash install.sh ai-research-explore-upgraded
python3 scripts/doctor.py
```

See `references/uninstall_reinstall.md`.

## Use (after install)

```text
/ai-research-explore-upgraded freeze campaign from current_research=commit:abc123 task_family=image-cls dataset=cifar10 benchmark=top1
```

### Slash invocation examples

After install, invoke the skill slug:

```text
/ai-research-explore-upgraded freeze campaign from current_research=commit:abc123 task_family=image-cls dataset=cifar10 benchmark=top1
```

```text
/ai-research-explore-upgraded explore candidate ideas on frozen campaign; write explore_outputs; do not claim done
```

```text
/ai-research-explore-upgraded verify -- run scripts/verify_phase.py --require-smoke --require-claim-ledger before any done language
```

```text
/ai-research-explore-upgraded resume -- check baseline_freeze_check then continue from last explore_outputs
```

```text
/ai-research-explore-upgraded audit claims -- claim_ledger audit + scientific_claim_audit; fail closed on unverified
```

Args are natural-language; the skill maps them onto campaign freeze, explore,
and verify procedures in `SKILL.md`.

## Eval harness

```bash
python3 evals/run_harness.py
```

See `COMPARISON.md` for with/without vs incumbent.

## Upstream

See `UPSTREAM.md`. Upgrade plan: `UPGRADE_PLAN.md`. Forge log: `USEFULNESS_FORGE.md`.

## First run

```bash
bash install.sh ai-research-explore-upgraded
python3 scripts/doctor.py
python3 scripts/post_install_smoke.py --skip-dest
cp templates/campaign.default.json campaign.json
# edit REPLACE_* fields, then:
python3 scripts/campaign_schema_validate.py --campaign campaign.json
python3 scripts/baseline_freeze_check.py --root . write-freeze
```

Details: `references/first_run_ux.md` and `templates/README.md`.

## Args validation

```bash
python3 scripts/validate_args.py --schema
```

See `references/validate_args.md`.

## Agent metadata

See `agents/openai.yaml` and `references/agent_yaml_polish.md`.

## Resume after interrupt

```bash
python3 scripts/checkpoint.py read --root .
python3 scripts/resume_campaign.py --root .
python3 scripts/baseline_freeze_check.py --root . check
```

Details: `references/resume_procedure.md`.

## Usefulness

See [`USEFULNESS.md`](USEFULNESS.md) for the end-state summary vs incumbent.
