# Verify Gate Contract

Independent verification before an explore campaign may claim **done**.

This upgrade closes an incumbent gap: `ai-research-explore` writes
`explore_outputs/` and can stop when files exist, without a deterministic
false-done check. Automated software research needs a gate that refuses done
when evidence is incomplete — without promising novelty proof.

## When to run

Run `scripts/verify_gate.py --root <campaign_root>`:

1. Before any human-facing "done" / "success" / "SOTA" language.
2. After smoke validation and before budget closeout.
3. As the last phase of `orchestrate_explore` verify wrappers.

## Required artifacts (fail-closed)

Under `explore_outputs/`:

| Artifact | Rule |
|----------|------|
| `SCIENTIFIC_CHANGELOG.md` | Non-empty (≥40 chars) |
| `COMPARABILITY_REPORT.md` | Non-empty and must mention baseline, metric, and split |

## Optional strong signals (flags)

| Flag | Artifact / rule |
|------|-----------------|
| `--require-smoke` | `TRANSPLANT_SMOKE_REPORT.md` non-empty |
| `--require-claim-ledger` | `CLAIM_LEDGER.json` with no unverified claims |

Claim statuses allowed before done: `verified`, `retracted`, `deferred`.

## False-done rule

If `explore_outputs/campaign_meta.json` has `"claimed_done": true` (or a
`CLAIMED_DONE` marker file exists) **and** any check fails, the gate decision
is `FAIL` with reason `claimed_done with failing checks — false-done refused`.

## Outputs

- stdout: JSON `{decision, reasons, checks, ...}`
- exit code: `0` PASS / `1` FAIL
- optional write: `explore_outputs/VERIFY_GATE_REPORT.json`

## What this gate does **not** prove

- Novelty or significance
- Global benchmark completeness
- Trusted reproduction success
- That metrics are scientifically meaningful

It only blocks incomplete evidence packaging before done.

## Agent procedure (checklist)

1. Confirm `current_research` still frozen.
2. Ensure changelog + comparability report written with substance.
3. Run smoke gate when code/run touched; attach smoke report.
4. Sync claim ledger; mark unverified claims deferred or retract.
5. `python3 scripts/verify_gate.py --root . --require-smoke` (tighten flags as needed).
6. Only then allow done language in the campaign summary.
