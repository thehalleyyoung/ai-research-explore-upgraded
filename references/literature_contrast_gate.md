# Literature Contrast Gate

## Purpose

Block novelty-adjacent language when literature contrast is missing or thin.
This does **not** prove novelty; it only requires packaging for audit.

## Artifact

`explore_outputs/LITERATURE_CONTRAST.md` must include tokens/sections:

- **seeds** — which seed papers / SOTA refs were contrasted
- **overlap** — what the candidate shares with prior work
- **delta** — hypothesized difference (method/data/eval)
- **limits** — what was not searched / not verified

Plus at least one citation marker (`arxiv:`, `doi:`, URL, or `[n]`).

If the text uses novelty-adjacent words (`novel`, `first to`, `SOTA claim`, …),
it must also include a non-novelty disclaimer such as `not a novelty proof` or
`hypothesis only`.

## Command

```bash
python3 scripts/literature_contrast_gate.py --root .
```

## Agent procedure

1. Resolve seed sources (campaign `sota_reference` + lookup outputs).
2. Write contrast with seeds/overlap/delta/limits.
3. Run the gate before any novelty-adjacent summary language.
4. Keep claims in the claim ledger at `deferred` until literature work deepens.
