# Upgrade forge

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

Query context: automated software research.

### Ask (r1)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent ends campaigns when artifacts exist, without an independent false-done gate. Add a deterministic `verify_gate` that refuses done unless smoke, comparability, claim ledger, and required explore_outputs checks pass — so automated research cannot declare success on prompt theater alone.


## Round 1 — T1-verify (buff)

**Gap:** incumbent stops when explore_outputs exist — no independent false-done gate

**Addition:** Added scripts/verify_gate.py + verify_gate_contract.md + SKILL Verify Gate section + with/without/claimed_done fixtures and evals/run_verify_gate_eval.py

**Chars changed:** 12753 (min 1000)

**Commit:** `53fee62`

### Ask (r2)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent prose can assert gains without a structured claim↔evidence ledger. Add `claim_ledger.py` plus an evidence contract so every scientific claim is tracked as verified/deferred/retracted with citations — fail-closed when unverified claims remain at done time.

