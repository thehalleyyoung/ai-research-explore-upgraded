# Idempotent re-entry

Re-running freeze/explore after a successful checkpoint wastes budget and can
clobber artifacts. `scripts/idempotent_reentry.py` guards phase entry.

## Decisions

| Decision | Exit | Meaning |
|----------|------|---------|
| `PASS` | 0 | Proceed or resume same phase |
| `SKIP` | 3 | Phase already `status=ok` — do not redo |
| `REFUSE` | 4 | Requested phase is behind a completed later phase |

## Usage

```bash
python3 scripts/idempotent_reentry.py --root . --phase explore
python3 scripts/idempotent_reentry.py --root . --phase freeze --force
```

## Agent rule

Before starting a phase, run the guard. On SKIP, advance. On REFUSE, explain
regression risk. Only `--force` with user authorization.
