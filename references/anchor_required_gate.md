# Anchor Required Gate (fail-closed)

```bash
python3 scripts/anchor_required_gate.py --campaign campaign.json
```

FAIL when `current_research` is missing, empty, or invalid. Accepts hash-like
ids or prefixed anchors (`commit:`, `run:`, `checkpoint:`, `branch:`, `model:`, `state:`).
