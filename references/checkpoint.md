# Checkpoint procedure

Incumbent explore loops lose progress on interrupt: there is no durable cursor
between freeze → explore → verify. `scripts/checkpoint.py` writes JSON
checkpoints under `.explore_checkpoints/` and mirrors a pointer into
`campaign_state.json`.

## Commands

```bash
python3 scripts/checkpoint.py write \
  --root . \
  --campaign-id demo-campaign \
  --phase explore \
  --status partial \
  --artifact explore_outputs=explore_outputs/ \
  --cursor-json '{"idea_index":2,"selected_idea":"idea-3"}' \
  --notes "interrupted after ranking"

python3 scripts/checkpoint.py read --root .
python3 scripts/checkpoint.py list --root .
```

## Status values

| Status | Meaning |
|--------|---------|
| `ok` | Phase completed cleanly |
| `partial` | Usable artifacts exist; safe to resume |
| `blocked` | Waiting on human / missing anchor |
| `failed` | Hard failure; see `failure` object |

## Resume rule

On resume, load `LATEST.json` (or `--id`), verify referenced artifact paths still
exist, then continue from `cursor` without re-freezing baselines unless
`baseline_freeze_check` says drift.

See also: `scripts/resume_campaign.py` (later rounds) and failure taxonomy.
