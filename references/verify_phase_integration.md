# Verify Phase Integration

## Role

`scripts/verify_phase.py` is the orchestrator-compatible closeout phase for
automated software research campaigns. It chains:

1. `artifact_completeness.py`
2. `comparability_check.py`
3. optional `smoke_gate.py` / `claim_ledger.py audit`
4. `verify_gate.py`
5. records `pre_done_status.py` board when present

## Invocation

```bash
python3 scripts/verify_phase.py --root . --require-smoke --require-claim-ledger
```

Agents using `orchestrate_explore.py` should call verify_phase after write_outputs
and before any done language. Exit code 1 ⇒ campaign not closable.

## Orchestrator note

This package keeps `orchestrate_explore.py` intact for incumbent compatibility.
The upgrade path is: plan/execute as before → write outputs → **verify_phase** →
only then close. See SKILL.md Verify Phase section.

## Limits

Does not replace scientific judgment; does not prove novelty or SOTA.
