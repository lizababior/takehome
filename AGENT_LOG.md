# AGENT_LOG.md

Roughly an hour up front getting oriented, about two hours on the runtime harness, and about two on the eval system and writeup.

Before building I spent time figuring out what the audit actually needed to be. I threw together a quick MVP in a separate folder just to see what a bare LLM call would return for a store, and where it fell short. After that I did a clean rebuild from scratch rather than carry the MVP forward.

The agent did most of the actual coding. The direction I kept repeating was to push as much as possible into plain rule-based code first and only touch the system prompt once that was exhausted. That is why a lot of the reliability comes from things like the enum-constrained output and the deterministic re-anchoring of citations, not from prompt wording. I built it in small slices, one piece at a time, and ran each one before moving on.

I took the wheel on the design and the taste. The agent was good at proposing options and comparing tradeoffs on things I did not know well, like which external services could fill the technical checks, but the final calls were mine.

One honest note on where the agent struggled. Quote grounding took a few passes to get right, because the model would paraphrase evidence or cite it to the wrong page, and I had to keep tightening the deterministic checks until the reports passed the gate cleanly.
