# Resume procedure (operator + agent)

End-to-end recovery when an explore campaign is interrupted, crashes, or returns
after a human checkpoint.

## Preconditions

1. Package healthy: `python3 scripts/doctor.py --skip-dest` (or full doctor).
2. Args understood: `python3 scripts/validate_args.py resume …` (optional).
3. Working directory is the campaign root (contains or will contain
   `campaign_state.json` / `.explore_checkpoints/`).

## Steps

### A. Locate state

```bash
python3 scripts/checkpoint.py list --root .
python3 scripts/checkpoint.py read --root .
python3 scripts/campaign_state_validate.py --state campaign_state.json
```

If no checkpoint exists, this is not a resume — start at freeze with
`templates/campaign.default.json`.

### B. Plan resume

```bash
python3 scripts/resume_campaign.py --root .
```

Interpret `decision`:

- `PASS` → execute `actions` in order.
- `BLOCKED` → resolve each `blockers[]` (missing artifacts, failed status).
- `FAIL` → create an initial checkpoint after freeze.

### C. Baseline drift check

Before continuing explore/verify:

```bash
python3 scripts/baseline_freeze_check.py --root . check
```

If freeze drifted, stop and re-authorize freeze (do not silently overwrite).

### D. Continue phase

| Phase on checkpoint | Continue with |
|---------------------|---------------|
| freeze | finish freeze artifacts → checkpoint `ok` |
| explore | `orchestrate_explore` from `cursor` → write_outputs → checkpoint |
| verify | `verify_phase` / `pre_done_status` |
| audit | claim ledger + scientific claim audit |

### E. Write new checkpoint

Always write a checkpoint at phase boundaries and on interrupt:

```bash
python3 scripts/checkpoint.py write --root . \
  --campaign-id "$ID" --phase explore --status partial \
  --cursor-json "$CURSOR" --artifact explore_outputs=explore_outputs/
```

### F. Done language

Never say done until `verify_phase` PASS. Resume does not skip verify gates.

## Anti-patterns

- Re-freezing baselines without drift evidence.
- Ignoring BLOCKED missing artifacts.
- Claiming resume success without a new checkpoint.
- Skipping fair-comparison / claim ledger on resumed verify.

### Idempotent re-entry

Before continuing a phase, run `scripts/idempotent_reentry.py` so completed
phases are not clobbered. See `references/idempotent_reentry.md`.
