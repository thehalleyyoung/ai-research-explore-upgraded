# Resume campaign procedure

`scripts/resume_campaign.py` loads the latest checkpoint (or `--id`) and emits a
**resume plan**: cursor, artifact health, blockers, and ordered next actions.

It is **plan-only** by default — it does not mutate campaign artifacts. Agents
execute the returned `actions` list after clearing `blockers`.

## Usage

```bash
python3 scripts/resume_campaign.py --root .
python3 scripts/resume_campaign.py --root . --id <checkpoint_id>
```

## Decision values

| Decision | Meaning |
|----------|---------|
| `PASS` | Safe to continue; follow `actions` |
| `BLOCKED` | Fix `blockers` first (failed/blocked status or missing artifacts) |
| `FAIL` | No checkpoint found |

## Typical flow

1. Interrupt during explore → prior round wrote `status=partial` checkpoint.
2. `resume_campaign.py` → PASS with cursor `idea_index`.
3. Continue `orchestrate_explore` from cursor; write new checkpoint.
4. If artifacts missing → BLOCKED → partial recovery (see later references).

## Pairing

- Write: `scripts/checkpoint.py`
- Resume plan: `scripts/resume_campaign.py`
- Baseline drift: `scripts/baseline_freeze_check.py`
