# Scientific Claim Checklist

Before publishing campaign summaries, audit prose for high-risk patterns:

| Pattern | Examples | Action |
|---------|----------|--------|
| SOTA | state-of-the-art, beats the leaderboard | Require frozen eval + ledger entry |
| Causal | causes, proves that, due to our method | Soften to associative; evidence |
| Global | always, never, guarantees | Scope to frozen split/budget |
| Novelty | novel contribution, first method to | Literature contrast + disclaimer |

## Command

```bash
python3 scripts/scientific_claim_audit.py --root .
```

Fail-closed when hits exist without adequate `CLAIM_LEDGER.json` coverage.

## Agent procedure

1. Draft changelog/summary conservatively.
2. Run audit; for each hit, add/adjust a ledger claim or rewrite the sentence.
3. Re-run until PASS; then verify_gate.
