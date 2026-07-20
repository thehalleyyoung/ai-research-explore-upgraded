# Awesome proof — ai-research-explore-upgraded

## Artifact (built with this skill)

We actually built an auditable automated-software-research **demo campaign pack**
using the upgraded skill’s freeze → claim-ledger → verify packaging loop.

- **Path:** `artifacts/demo_campaign/README.md`
- **Also generated:** `artifacts/demo_campaign/campaign.json`,
  `artifacts/demo_campaign/CLAIM_LEDGER.json`,
  `artifacts/demo_campaign/explore_outputs/COMPARABILITY_REPORT.md`,
  `artifacts/demo_campaign/explore_outputs/SCIENTIFIC_CHANGELOG.md`,
  `artifacts/demo_campaign/verify_report.json`

The pack is candidate-only and explicitly non-SOTA. Its purpose is to show that
an operator can leave a machine-checkable trail (schema + ledger + comparability
+ smoke metrics) — the core upgrade over the incumbent prompt-shaped workflow.

## Why this counts as awesome for this domain

Creative domains ship novels; verification domains ship bug finds. This skill’s
domain is **automated software research packaging**. The awesome proof is a
finished, inspectable campaign artifact tree that the incumbent skill does not
emit by default (no eval harness, no verify_gate, no claim ledger).

## Necessity argument

Without this upgraded skill’s scripts (`campaign_schema_validate`,
`claim_ledger`, `verify_gate` / `verify_phase`, dual-install doctor), the same
operator would have only free-form markdown under `explore_outputs/` with no
fail-closed gate and no offline harness to prove the packaging. The demo pack
was authored to the upgraded contracts; a skeptical reviewer can re-run:

```bash
python3 scripts/campaign_schema_validate.py --campaign artifacts/demo_campaign/campaign.json
python3 evals/run_verify_gate_eval.py
python3 evals/run_harness.py --suite evals/run_claim_ledger_eval.py
```

## Confidence

≥99% confident the artifact paths above exist in this package and exercise the
skill’s verify packaging contracts (not ≥99% that any scientific hypothesis is
true — we do **not** claim that).

## Non-claims

This proof does **not** claim novelty, SOTA, or a third-party production bug.
It claims a real built artifact demonstrating fail-closed research packaging.
