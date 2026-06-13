from __future__ import annotations

import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from firecrawl import Firecrawl

from llm import llm_json
from schemas import Competitor

load_dotenv()
RUNS = Path("runs")

QUERY_SYS = """\
Given a store's captured content, infer its CORE commercial category (what it actually sells and
competes on), not accessory or adjacent items in the catalog. Output JSON with keys:
- "category": the core category
- "search_query": a query that surfaces competing BRAND sites for that core category, e.g.
  "organic wellness tea brands"
- "positioning": one clause."""

TABLE_SYS = """\
Build a competitor table for a CRO audit from REAL web search results. Identify 3 or 4
(never fewer than 3) genuine direct competitor BRANDS in the store's core category. `domain` must be
each brand's OWN official website (brand.com), never a review site or aggregator URL, and never
invented. Do not pick brands from an adjacent or accessory category. Compare honestly. Keep every
table field short: one concrete phrase or sentence fragment.
Return JSON:
{"rows":[{"name","domain","positioning","makes_easier","store_edge","pattern_to_adapt"}]}
"""


def _json(raw: str) -> dict:
    return json.loads(re.sub(r"^```(json)?|```$", "", raw.strip(), flags=re.MULTILINE).strip())


def _store_context(slug: str, cap: int = 300) -> tuple[str, str, list[dict]]:
    manifest = json.loads((RUNS / slug / "manifest.json").read_text())
    parts = []
    for a in manifest:
        path = a.get("markdown_path")
        if a["role"] in ("homepage", "collection", "product") and path and Path(path).exists():
            facts = json.dumps(a.get("extracted_facts") or {})
            parts.append(
                f"[{a['role']}] {a['url']}\n"
                f"facts: {facts}\n" + " ".join(Path(path).read_text().split()[:cap])
            )
    home = next((a for a in manifest if a["role"] == "homepage"), manifest[0] if manifest else None)
    store = home["url"] if home else slug
    return store, "\n\n".join(parts), manifest


def _search(query: str, n: int = 10) -> list[dict]:
    data = Firecrawl().search(query, sources=["web"], limit=n)
    web = getattr(data, "web", None) or []
    return [
        {
            "url": getattr(w, "url", None),
            "title": getattr(w, "title", None),
            "description": getattr(w, "description", None),
        }
        for w in web
    ]


def build_competitors(slug: str) -> list[Competitor]:
    store, ctx, _ = _store_context(slug)
    model = os.environ.get("REASON_MODEL")
    q = _json(llm_json(QUERY_SYS, f"Store: {store}\n\n{ctx}", model=model, max_tokens=400))
    query = q.get("search_query") or q.get("category") or store
    results = _search(query)
    user = (
        f"Store: {store}\n"
        f"Positioning: {q.get('positioning', '')}\n"
        f"Category: {q.get('category', '')}\n\n"
        "Choose direct competitor brands for the store's CORE category above, not for accessory "
        "or adjacent products.\n\n"
        f"SEARCH RESULTS:\n{json.dumps(results, indent=2)}"
    )
    rows = _json(llm_json(TABLE_SYS, user, model=model, max_tokens=2000))["rows"]
    comps = [Competitor(**r) for r in rows]
    (RUNS / slug / "competitors.json").write_text(
        json.dumps([c.model_dump() for c in comps], indent=2)
    )
    return comps


if __name__ == "__main__":
    import sys

    for c in build_competitors(sys.argv[1]):
        print(f"  {c.name:24} {c.domain}")
