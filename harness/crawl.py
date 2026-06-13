from __future__ import annotations

import base64
import json
import re
import urllib.parse
from pathlib import Path

import requests
from dotenv import load_dotenv
from firecrawl import Firecrawl
from firecrawl.v2.types import JsonFormat, ScreenshotFormat

from schemas import Artifact

load_dotenv()

RUNS = Path("runs")

EXTRACT_SCHEMA = {
    "type": "object",
    "properties": {
        "price": {"type": ["string", "null"]},
        "review_count": {"type": ["integer", "null"]},
        "has_add_to_cart": {"type": "boolean"},
        "is_sold_out": {"type": "boolean"},
        "free_shipping_threshold": {"type": ["string", "null"]},
        "trust_signals": {"type": "array", "items": {"type": "string"}},
        "promotions": {"type": "array", "items": {"type": "string"}},
    },
}

# role -> (firecrawl map search query, how many surfaces to take)
ROLE_QUERIES = {
    "product": ("product", 3),
    "collection": ("collection category shop all", 2),
    "content": ("faq where to buy about shipping returns", 2),
}


def store_slug(url: str) -> str:
    host = urllib.parse.urlparse(_norm(url)).netloc.removeprefix("www.")
    return re.sub(r"[^a-z0-9]+", "-", host.lower()).strip("-") or "store"


def _norm(url: str) -> str:
    return (url if "://" in url else f"https://{url}").rstrip("/")


def _page_slug(url: str) -> str:
    path = urllib.parse.urlparse(url).path.strip("/") or "home"
    return re.sub(r"[^a-z0-9]+", "-", path.lower()).strip("-")[:60] or "home"


ASSET_RE = re.compile(r"\.(pdf|jpe?g|png|gif|svg|webp|zip|mp4|mov|css|js|xml|json)(\?|$)", re.I)


def _map_links(result) -> list[str]:
    links = getattr(result, "links", None) or []
    urls = [getattr(link, "url", link) for link in links]
    return [u for u in urls if not ASSET_RE.search(u)]


def select_surfaces(fc: Firecrawl, base: str) -> list[tuple[str, str]]:
    surfaces: list[tuple[str, str]] = [("homepage", base)]
    for role, (query, k) in ROLE_QUERIES.items():
        for url in _map_links(fc.map(base, search=query, limit=20))[:k]:
            surfaces.append((role, url))
    surfaces.append(("cart", f"{base}/cart"))

    seen, unique = set(), []
    for role, url in surfaces:
        key = url.rstrip("/")
        if key not in seen:
            seen.add(key)
            unique.append((role, url))
    return unique


def _save_screenshot(shot: str | None, path: Path) -> str | None:
    if not shot:
        return None
    if shot.startswith("http"):
        data = requests.get(shot, timeout=60).content
    else:
        data = base64.b64decode(shot.split(",", 1)[-1])
    path.write_bytes(data)
    return str(path)


def crawl_store(url: str) -> list[Artifact]:
    base = _norm(url)
    slug = store_slug(base)
    out = RUNS / slug
    (out / "pages").mkdir(parents=True, exist_ok=True)
    (out / "screenshots").mkdir(parents=True, exist_ok=True)

    fc = Firecrawl()
    surfaces = select_surfaces(fc, base)
    formats = [
        "markdown",
        ScreenshotFormat(type="screenshot", full_page=False),
        JsonFormat(
            type="json",
            prompt="Extract CRO-relevant facts visible on the page.",
            schema=EXTRACT_SCHEMA,
        ),
    ]
    job = fc.batch_scrape(
        [u for _, u in surfaces], formats=formats, only_main_content=True, max_concurrency=8
    )
    docs = getattr(job, "data", job) or []

    artifacts = []
    for idx, (role, surface_url) in enumerate(surfaces):
        aid = f"{role}_{_page_slug(surface_url)}"
        doc = docs[idx] if idx < len(docs) else None
        if not doc:  # partial firecrawl failure: record the surface honestly, do not drop it
            artifacts.append(Artifact(artifact_id=aid, role=role, url=surface_url))
            continue
        markdown = getattr(doc, "markdown", None)
        md_path = None
        if markdown:
            md_path = out / "pages" / f"{aid}.md"
            md_path.write_text(markdown)
        shot_path = _save_screenshot(
            getattr(doc, "screenshot", None), out / "screenshots" / f"{aid}.png"
        )
        metadata = getattr(doc, "metadata", None)
        artifacts.append(
            Artifact(
                artifact_id=aid,
                role=role,
                url=surface_url,
                status_code=metadata.status_code if metadata else None,
                screenshot_path=str(shot_path) if shot_path else None,
                markdown_path=str(md_path) if md_path else None,
                extracted_facts=getattr(doc, "json", None) or {},
            )
        )

    (out / "manifest.json").write_text(json.dumps([a.model_dump() for a in artifacts], indent=2))
    return artifacts


if __name__ == "__main__":
    import sys

    arts = crawl_store(sys.argv[1])
    for a in arts:
        print(f"{a.role:10} {a.status_code}  {a.url}")
