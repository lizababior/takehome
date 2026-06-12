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

QUERY_SYS = (
    'Given a store\'s captured content, output JSON {"category":"...",'
    '"search_query":"a query that surfaces competing BRAND sites, e.g. \'ginger chew brands\'",'
    '"positioning":"one clause"}'
)

TABLE_SYS = """\
Build a competitor table for a CRO audit from REAL web search results. Identify 3 or 4
(never fewer than 3) genuine direct competitor BRANDS from the results. `domain` must be each
brand's OWN official website (brand.com), never a review site or aggregator URL, and never invented.
Compare honestly. Return JSON:
{"rows":[{"name","domain","positioning","makes_easier","store_edge","pattern_to_adapt"}]}
"""


def _json(raw: str) -> dict:
    return json.loads(re.sub(r"^```(json)?|```$", "", raw.strip(), flags=re.MULTILINE).strip())


def _store_context(slug: str, cap: int = 300) -> tuple[str, str]:
    manifest = json.loads((RUNS / slug / "manifest.json").read_text())
    parts = []
    for a in manifest:
        path = a.get("markdown_path")
        if a["role"] in ("homepage", "product") and path and Path(path).exists():
            parts.append(f"[{a['role']}] " + " ".join(Path(path).read_text().split()[:cap]))
    store = manifest[0]["url"] if manifest else slug
    return store, "\n\n".join(parts)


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
    store, ctx = _store_context(slug)
    model = os.environ.get("REASON_MODEL")
    q = _json(llm_json(QUERY_SYS, f"Store: {store}\n\n{ctx}", model=model, max_tokens=400))
    results = _search(q["search_query"])
    user = (
        f"Store: {store}\nPositioning: {q['positioning']}\nCategory: {q['category']}\n\n"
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
