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
Compare honestly. Keep every table field short: one concrete phrase or sentence fragment.
Return JSON:
{"rows":[{"name","domain","positioning","makes_easier","store_edge","pattern_to_adapt"}]}
"""

CORE_CATEGORY_HINTS = [
    {
        "key": "tea",
        "markers": ("tea", "teas", "loose leaf", "sencha", "sleep tea", "herbal"),
        "category": "organic wellness tea",
        "search_query": "organic wellness tea brands",
        "exclude": "ceramics, pottery, mugs, cups, infusers, accessories",
    },
    {
        "key": "ginger",
        "markers": ("ginger", "gin gins", "ginger chews", "ginger candy"),
        "category": "ginger candy and ginger wellness products",
        "search_query": "ginger chews ginger candy brands",
        "exclude": "recipe blogs, marketplaces, wholesale ingredient suppliers",
    },
]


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
    store = manifest[0]["url"] if manifest else slug
    return store, "\n\n".join(parts), manifest


def _category_hint(manifest: list[dict], ctx: str) -> dict | None:
    haystack = " ".join(
        [
            ctx,
            *(a.get("url", "") for a in manifest),
            *(json.dumps(a.get("extracted_facts") or {}) for a in manifest),
        ]
    ).lower()
    scores = []
    for hint in CORE_CATEGORY_HINTS:
        score = sum(haystack.count(marker) for marker in hint["markers"])
        scores.append((score, hint))
    score, hint = max(scores, key=lambda item: item[0])
    return hint if score > 0 else None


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
    store, ctx, manifest = _store_context(slug)
    hint = _category_hint(manifest, ctx)
    model = os.environ.get("REASON_MODEL")
    hint_text = ""
    if hint:
        hint_text = (
            f"\n\nCore category hint: {hint['category']}\n"
            f"Use this search query unless the evidence clearly contradicts it: "
            f"{hint['search_query']}\n"
            f"Do not choose competitors primarily known for: {hint['exclude']}.\n"
            "Accessory products in the catalog are not the competitive category."
        )
    q = _json(
        llm_json(QUERY_SYS, f"Store: {store}\n\n{ctx}{hint_text}", model=model, max_tokens=400)
    )
    if hint:
        q["category"] = hint["category"]
        q["search_query"] = hint["search_query"]
    results = _search(q["search_query"])
    user = (
        f"Store: {store}\nPositioning: {q['positioning']}\nCategory: {q['category']}\n\n"
        "Choose competitors for the store's core category, not for accessory products. "
        "Exclude brands primarily known for: "
        f"{hint['exclude'] if hint else 'unrelated adjacent categories'}.\n\n"
        f"SEARCH RESULTS:\n{json.dumps(results, indent=2)}"
    )
    rows = _json(llm_json(TABLE_SYS, user, model=model, max_tokens=2000))["rows"]
    if hint:
        invalid = _invalid_for_hint(rows, hint)
        if invalid:
            raise ValueError(
                f"competitor rows do not match core category '{hint['category']}': "
                + "; ".join(invalid)
            )
    comps = [Competitor(**r) for r in rows]
    (RUNS / slug / "competitors.json").write_text(
        json.dumps([c.model_dump() for c in comps], indent=2)
    )
    return comps


def _invalid_for_hint(rows: list[dict], hint: dict) -> list[str]:
    if hint["key"] != "tea":
        return []
    allowed = ("tea", "herbal", "wellness", "botanical", "infusion", "tisane")
    forbidden = ("ceramic", "pottery", "mug", "cup", "dinnerware")
    invalid = []
    for row in rows:
        text = " ".join(str(v) for v in row.values()).lower()
        if any(term in text for term in forbidden) and not any(term in text for term in allowed):
            invalid.append(f"{row.get('name', 'unknown')} looks accessory-led")
    return invalid


if __name__ == "__main__":
    import sys

    for c in build_competitors(sys.argv[1]):
        print(f"  {c.name:24} {c.domain}")
