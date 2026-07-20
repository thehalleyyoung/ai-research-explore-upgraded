# Idea hit-rate metrics

Hit-rate answers: of ideas we actually executed, how many showed positive
evidence? This is **not** novelty proof — only a local usefulness signal.

## Definition

```
hit_rate = ideas_improved / max(ideas_executed, 1)
exec_rate = ideas_executed / max(ideas_total, 1)
```

## Usage

```bash
python3 scripts/idea_hit_rate.py --root . \
  --rank-json explore_outputs/IDEA_RANK.json \
  --executed-id idea-1 --executed-id idea-2 \
  --improved-id idea-1

python3 scripts/idea_hit_rate.py --root . --evidence-json metrics/idea_evidence.json
```

Writes `metrics/idea_hit_rate.json` for `metrics_rollup.py`.
