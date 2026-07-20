# Smoke Gate Procedure

1. After a candidate transplant, write `TRANSPLANT_SMOKE_REPORT.md` with explicit statuses.
2. Minimum recommended checks: syntax parse, import sanity, short-run command.
3. `python3 scripts/smoke_gate.py --root .`
4. On FAIL: fix structural blockers; do not widen the experiment budget.
5. Smoke PASS ≠ correctness, ≠ benchmark validity, ≠ novelty.
