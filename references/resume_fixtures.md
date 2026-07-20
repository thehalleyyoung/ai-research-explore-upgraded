# Resume eval fixtures (with / without)

Deterministic fixtures prove resume behavior offline:

| Fixture | Path | Expected `resume_campaign` |
|---------|------|----------------------------|
| With checkpoint | `evals/fixtures/resume/with_checkpoint` | PASS or BLOCKED (never FAIL for missing ckpt) |
| Without checkpoint | `evals/fixtures/resume/without_checkpoint` | FAIL |

```bash
python3 scripts/resume_campaign.py --root evals/fixtures/resume/with_checkpoint
python3 scripts/resume_campaign.py --root evals/fixtures/resume/without_checkpoint
python3 evals/run_resume_fixtures_eval.py
```

Incumbent has no with/without resume fixtures; upgraded packages them for harness replay.
