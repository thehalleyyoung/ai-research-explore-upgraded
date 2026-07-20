# Args validation CLI

Agents often invent slash flags or omit campaign cues. `scripts/validate_args.py`
fail-closes empty/thin args and warns on unknown flags before orchestration.

## Usage

```bash
python3 scripts/validate_args.py freeze current_research=commit:abc task_family=image-cls dataset=cifar10
python3 scripts/validate_args.py --raw "verify --require-smoke --require-claim-ledger"
python3 scripts/validate_args.py --schema
python3 scripts/validate_args.py   # empty → FAIL
```

## Decisions

| Input | Decision |
|-------|----------|
| empty | FAIL `empty` |
| no freeze\|explore\|verify\|resume\|audit cue | FAIL `missing_intent` |
| freeze/explore/resume with only a trigger word | FAIL `thin_args` |
| unknown `--flag` | WARN `unknown_flag` (does not alone FAIL) |
| well-formed intent + cues/flags | PASS |

## Wire-in

1. Before `orchestrate_explore.py`, run validate_args on the user slash tail.
2. On FAIL, surface `findings[].message` / `hint` — do not invent campaign fields.
3. On PASS, continue freeze → explore → verify rhythm.

See also: `references/slash_args_schema.md`.
