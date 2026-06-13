# Qosmic audit harness

Point it at a Shopify storefront URL and it produces a CRO audit: an executive summary, 10 experiments spanning five pillars, a competitor table, and ~15 technical checks. Every claim is tied to a real artifact captured during the crawl, and a deterministic eval gate rejects reports that aren't.

```bash
uv sync
cp .env.example .env   # add ANTHROPIC_API_KEY, FIRECRAWL_API_KEY, PSI_API_KEY

uv run python -m harness.pipeline gingerpeople.com
# → sample_output/gingerpeople-com_audit.json + .md
```

## How it works

An audit runs as a fixed pipeline. Each stage writes artifacts under `runs/<slug>/`, and the next stage only ever reasons over what's actually there.

1. **Crawl** (`crawl.py`) — visit a representative set of surfaces (homepage, products, a collection, cart, key content) and capture screenshots, page markdown, and structured facts into a manifest of `Artifact`s.
2. **Tech checks** (`techchecks.py`) — deterministic HTTP probes plus Lighthouse via PageSpeed Insights. Nothing is faked: a check that can't run is marked `Unmeasured` rather than guessed.
3. **Competitors** (`competitors.py`) — discover real competitor brands via web search, each cited to its own domain.
4. **Reason** (`reason.py`) — infer the commerce model from evidence and produce exactly 10 experiments, each citing an `artifact_id` plus a typed proof (quote, visual observation, or technical check). Behavior lives in `harness/prompts/reason.md`.
5. **Repair** (`repair.py`) — re-anchor any experiment whose citation broke, and only re-ask the model if deterministic repair can't fix it.
6. **Assemble** (`assemble.py`) — build the `AuditReport`, run `structural_violations()`, emit JSON + markdown.

The structure is one source of truth: `schemas/contract.py`. The reasoning contract is shared between the headless pipeline and a coding agent driven by `AGENTS.md`.

## The eval gate

The headline isn't the runtime — it's the loop around it. The gate (`evals/`) runs on every report, uses no LLM, and costs almost nothing:

- **structural** — 10 experiments, all 5 pillars, every field present
- **citations** — every evidence id points at a real crawled artifact
- **proof** — each quote / screenshot / tech-check proof actually appears in what was crawled, not just that a file exists
- **substance** — reports aren't degenerate or all-visual

```bash
uv run python -m evals.runner <slug> sample_output/<slug>_audit.json   # score one report
uv run python -m evals.passk 3                                         # pass@3 across the dataset
```

`pass@k` is how reliability gets talked about here instead of "it works." The roadmap to making this gate self-improving — a regression suite grown from real failures, a calibrated semantic judge, and a kappa-gated path to letting the eval change itself — is in `EVAL_LOOP.md`.

## Layout

```
harness/       crawl → tech → competitors → reason → repair → assemble
  prompts/     reason.md, writing.md — shared reasoning contract
evals/         deterministic gate + pass@k runner
schemas/       contract.py — the AuditReport schema, single source of truth
sample_output/ generated audits (gingerpeople, zenrojas, gymshark, paramountshop, kyliecosmetics)
runs/<slug>/   per-audit working artifacts (manifest, screenshots, markdown, tech_checks.json)
AGENTS.md      the same procedure, driven by a coding agent
```

## Notes

- Final tech-check statuses are only `Pass` / `Warn` / `Fail`; internal `Unmeasured` maps to `Warn`.
- No store-specific shortcuts — the same procedure runs on any storefront. The dataset in `evals/dataset.py` spans food, tea, apparel, entertainment, and beauty for exactly this reason.
- Most of the reliability comes from rule-based code (enum-constrained output, deterministic re-anchoring) rather than prompt wording. See `AGENT_LOG.md` and `WORKFLOWS.md`.
