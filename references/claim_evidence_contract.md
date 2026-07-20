# Claim ↔ Evidence Contract

Every scientific claim produced during an explore campaign must appear in
`explore_outputs/CLAIM_LEDGER.json` with an explicit status and evidence list.

## Why (incumbent gap)

`ai-research-explore` can narrate candidate gains in free-form markdown without
a machine-checkable claim inventory. Automated software research needs a ledger
so unverified assertions cannot silently become "done."

## Schema

```json
{
  "version": 1,
  "updated_at": "ISO-8601Z",
  "claims": [
    {
      "id": "c-...",
      "text": "one atomic claim",
      "status": "proposed|unverified|verified|retracted|deferred",
      "evidence": ["path or locator", "..."],
      "created_at": "ISO-8601Z"
    }
  ]
}
```

## Status meanings

| Status | Meaning | Allowed at done? |
|--------|---------|------------------|
| `proposed` | Idea only, no packaging | No |
| `unverified` | Stated but not backed | No |
| `verified` | Evidence list non-empty and reviewed | Yes |
| `retracted` | Explicitly withdrawn | Yes |
| `deferred` | Parked with reason in evidence/notes | Yes |

## Agent procedure

1. When writing a claim into changelog or summary, also `claim_ledger.py add`.
2. Prefer atomic claims (one variable, one metric, one split).
3. `verified` requires non-empty `evidence[]` (artifact path, run id, or citation).
4. Before done: `python3 scripts/claim_ledger.py audit --root .`
5. Wire with `verify_gate.py --require-claim-ledger`.

## What the ledger does not prove

- That evidence is correct or complete
- Novelty / SOTA / significance
- That deferred claims will ever be verified

It proves only that claims are inventoried and status-gated.
