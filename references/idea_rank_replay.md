# Idea Rank Replay

Deterministic scoring for regression tests (not a substitute for full idea_ranking pass).

```bash
python3 scripts/idea_rank_replay.py --ideas-json ideas.json --expect-top idea_a
```

Score = (expected_gain * success_likelihood) / (cost * patch_surface).
Ties break by idea id ascending after score descending.
