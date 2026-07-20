# Dual-Install Verification

## Command

```bash
bash install.sh ai-research-explore-upgraded
bash install.sh --dry-run
bash install.sh --no-verify   # not recommended
```

## What is verified

Both `~/.claude/skills/<name>` and `~/.cursor/skills/<name>` must contain:

- `SKILL.md`
- `scripts/verify_gate.py`
- `scripts/verify_phase.py`
- `evals/run_harness.py`
- `install.sh`

A receipt is written to `forge/install_receipt.json` (local; not required in git).

## Procedure

1. Run install from a clean clone (not from an already-installed destination).
2. Confirm both destinations print `install verified`.
3. Optionally run `python3 scripts/doctor.py` (round 24) for deeper health checks.
