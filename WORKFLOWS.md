# How I work with coding agents

I use Claude Code 90% of the time, sometimes Codex. I work in small steps. Before any real building I make it plan with me, usually with `/grill-with-docs`, so we agree on the goal, the schemas and the design first. I like to start from the simplest thing that runs, a bare baseline or a quick prototype, and eyeball the output myself before I trust it. Then we build up where it falls short, one piece at a time. When a topic is new to me I lean on the agent's knowledge, I ask it to compare the options and the tradeoffs and we pick the path together.

I take the wheel a lot. The agent drives the boring parts, the deterministic code, the refactors, and I keep the design calls and the direction. My main rule is to push as much logic as possible into plain rule-based code first, and only tweak the system prompt once that is exhausted. I want lean, readable code and no over-engineering, so I review every step and stop early when something feels off.

The skills I lean on most:

- `/grill-with-docs` to stress-test a plan
- `/prototype` to throw a fast baseline
- `/improve-codebase-architecture` when the structure starts to bug me
- `/caveman` when I want fewer tokens
- `/autoskill` to fold my corrections back into the skills so I do not repeat myself
- `/de-slopify` to strip AI slop before I ship
- `/handoff` to pass a session to another agent without losing context
- `/zoom-out` to step back and check the big picture
