# Upgrade forge

Incumbent: `lllllllama/rigorpilot-skills@ai-research-explore`

Query context: automated software research.

### Ask (r1)

How can I make this fundamentally better/more useful/more likely to be used vs `lllllllama/rigorpilot-skills@ai-research-explore` for automated software research?

**Answer:** Incumbent ends campaigns when artifacts exist, without an independent false-done gate. Add a deterministic `verify_gate` that refuses done unless smoke, comparability, claim ledger, and required explore_outputs checks pass — so automated research cannot declare success on prompt theater alone.

