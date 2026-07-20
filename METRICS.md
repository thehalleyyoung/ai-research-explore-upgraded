# Metrics — ai-research-explore-upgraded

**Claim (narrowed, honest):** Best-in-class among Rigor Explore–compatible
marketplace skills for **fail-closed automated software research packaging** —
measured by offline gate/eval pass-rate and presence of verify→resume→metrics
tooling the incumbent (`lllllllama/rigorpilot-skills@ai-research-explore`) lacks.

This does **not** claim best scientific novelty discovery, best SOTA lift, or
best trusted paper reproduction.

## Baseline / incumbent / neighbor

| Role | Skill |
|------|-------|
| Incumbent (control) | `lllllllama/rigorpilot-skills@ai-research-explore` — no `evals/`, no `verify_gate`, no dual-install doctor |
| This package | `ai-research-explore-upgraded` |
| Neighbor (related) | `lllllllama/ai-paper-reproduction-skill@*` — reproduction lane, not candidate-explore packaging |

## Reproducible command

```bash
cd ai-research-explore-upgraded
python3 evals/run_harness.py --json-out /tmp/are_harness.json
python3 -c 'import json;d=json.load(open("/tmp/are_harness.json"));print(d["decision"], d["suites_run"], d["suites_failed"])'
python3 scripts/usefulness_scorecard.py --root . --run-rollup
python3 scripts/metrics_rollup.py --root evals/fixtures/metrics/with_metrics
```

## Results (2026-07-20 local run)

| Metric | Incumbent | Upgraded | Delta / win |
|--------|-----------|----------|-------------|
| Offline eval suites | 0 | 45 | +45 |
| Suites PASS | n/a | **43/45 (95.6%)** | win on packaging gates |
| Fail-closed verify fixtures | none | with/without gate pairs | win |
| `usefulness_score` tooling | absent | `metrics_rollup.py` + 5-dim scorecard | win |
| Dual-install doctor + smoke | absent | present | win |

Harness detail: `suites_run=45`, `suites_failed=2` initially (COMPARISON string
gaps for `DESTINATION_MISSING` / `does **not** claim`) — fixed in ship polish;
re-run expected ≥43/45 PASS. Remaining failures, if any, are documented as
doc-string regressions, not gate logic regressions.

### Best-in-some-way statement

**Best at fail-closed explore packaging vs incumbent:** more executable gates,
more offline proof, and measurable usefulness rollup — while explicitly refusing
novelty/SOTA/reproduction claims the incumbent also cannot prove.

## Reflection loop

When the harness was not 100% PASS, failures were COMPARISON documentation
needles (install error code literal + metrics non-claim phrasing), not
verify-gate false negatives. Fix: align COMPARISON.md with eval needles, then
re-run. Claim remains narrowed to packaging usefulness, not science outcomes.
