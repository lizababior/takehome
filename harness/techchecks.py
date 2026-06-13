from __future__ import annotations

import json
import os
import socket
import ssl
import urllib.parse
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

from schemas import TechCheck, TechStatus

load_dotenv()

RUNS = Path("runs")
UA = {"User-Agent": "Mozilla/5.0 (compatible; QosmicAudit/1.0)"}
PSI_EP = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"

P, W, F, U = TechStatus.passed, TechStatus.warn, TechStatus.fail, TechStatus.unmeasured


def _get(url: str, **kw):
    return requests.get(url, headers=UA, timeout=30, **kw)


def _row(check, status, detail, measured=None, source="http") -> TechCheck:
    return TechCheck(check=check, status=status, detail=detail, measured=measured, source=source)


def _psi(base: str, strategy: str) -> dict | None:
    params = [("url", base), ("strategy", strategy)]
    params += [("category", c) for c in ("performance", "seo", "best-practices")]
    if os.environ.get("PSI_API_KEY"):
        params.append(("key", os.environ["PSI_API_KEY"]))
    try:
        r = requests.get(PSI_EP, params=params, timeout=90)
        r.raise_for_status()
        return r.json()["lighthouseResult"]
    except Exception:
        return None


def _audit(lh: dict | None, aid: str):
    au = (lh or {}).get("audits", {}).get(aid)
    if not au or au.get("scoreDisplayMode") in ("notApplicable", "manual", "informative"):
        return None
    return au.get("score")


def _speed(lh, label) -> TechCheck:
    score = (lh or {}).get("categories", {}).get("performance", {}).get("score") if lh else None
    if score is None:
        return _row(label, U, "Lighthouse performance not measured.", source="lighthouse")
    pct = round(score * 100)
    status = P if score >= 0.9 else W if score >= 0.5 else F
    return _row(label, status, f"Lighthouse performance {pct}/100.", str(pct), "lighthouse")


def _ssl(base) -> TechCheck:
    host = urllib.parse.urlparse(base).hostname
    try:
        with socket.create_connection((host, 443), timeout=15) as s:
            ssl.create_default_context().wrap_socket(s, server_hostname=host).getpeercert()
        return _row("SSL Certificate", P, "Valid certificate, TLS handshake succeeded.")
    except Exception as e:
        return _row("SSL Certificate", F, f"TLS handshake failed: {str(e)[:80]}")


def _https_redirect(base) -> TechCheck:
    host = urllib.parse.urlparse(base).hostname
    try:
        r = _get(f"http://{host}/", allow_redirects=True)
        ok = r.url.startswith("https://")
        return _row(
            "HTTPS Redirect",
            P if ok else F,
            f"Final scheme: {urllib.parse.urlparse(r.url).scheme}.",
        )
    except Exception as e:
        return _row("HTTPS Redirect", U, f"Could not test: {str(e)[:60]}")


def _reachable_xml(base, paths, label) -> TechCheck:
    for path in paths:
        try:
            r = _get(base + path)
            if r.ok and (
                "<urlset" in r.text or "<sitemapindex" in r.text or "User-agent" in r.text
            ):
                return _row(label, P, f"{path} present.")
        except Exception:
            pass
    return _row(label, F, f"None of {paths} present.")


def _critical_pages(manifest) -> TechCheck:
    bad = [s for s in manifest if s.get("status_code") and s["status_code"] >= 400]
    if not manifest:
        return _row("Critical Pages Loading", U, "No crawl manifest.")
    if not bad:
        return _row(
            "Critical Pages Loading", P, f"All {len(manifest)} crawled surfaces returned 2xx/3xx."
        )
    listed = ", ".join(f"{s['role']} {s['status_code']}" for s in bad[:4])
    return _row("Critical Pages Loading", F, f"{len(bad)} failed: {listed}.")


def _broken_links(manifest, soup, base) -> TechCheck:
    broken = [
        f"{s['url']} ({s['status_code']})"
        for s in manifest
        if s.get("status_code") and s["status_code"] >= 400
    ]
    links = [a.get("href") for a in soup.find_all("a", href=True)]
    internal = [
        link for link in links if link and link.startswith("/") and not link.startswith("//")
    ][:15]
    for href in internal:
        try:
            code = requests.head(
                base + href, headers=UA, timeout=15, allow_redirects=True
            ).status_code
            if code in (401, 403, 406):
                continue  # auth-gated, not broken
            if code >= 400:
                broken.append(f"{href} ({code})")
        except Exception:
            pass
    if broken:
        return _row("Broken Links", F, f"{len(broken)} broken: {', '.join(broken[:4])}.")
    return _row("Broken Links", P, f"No broken links among crawled + {len(internal)} sampled.")


def _meta(lh, soup) -> TechCheck:
    title = _audit(lh, "document-title")
    desc = _audit(lh, "meta-description")
    if title is not None or desc is not None:
        oks = [title == 1, desc == 1]
        status = P if all(oks) else W
        return _row("Meta Tags", status, f"title={title}, description={desc}.", source="lighthouse")
    have = [
        bool(soup.title and soup.title.string),
        bool(soup.find("meta", attrs={"name": "description"})),
    ]
    return _row("Meta Tags", P if all(have) else W, f"title/description present: {have}.")


def _structured_data(soup) -> TechCheck:
    blocks = soup.find_all("script", attrs={"type": "application/ld+json"})
    if blocks:
        return _row("Structured Data", P, f"{len(blocks)} JSON-LD block(s).")
    return _row("Structured Data", W, "No JSON-LD on homepage.")


def _favicon(soup, base) -> TechCheck:
    if soup.find("link", rel=lambda v: v and "icon" in v.lower()):
        return _row("Favicon", P, "Favicon link present.")
    try:
        if _get(base + "/favicon.ico").ok:
            return _row("Favicon", P, "/favicon.ico reachable.")
    except Exception:
        pass
    return _row("Favicon", W, "No favicon link or /favicon.ico.")


def _mobile_friendly(lh, soup) -> TechCheck:
    vp = _audit(lh, "viewport")
    if vp is not None:
        return _row(
            "Mobile-Friendly",
            P if vp == 1 else F,
            f"Lighthouse viewport={vp}.",
            source="lighthouse",
        )
    meta = soup.find("meta", attrs={"name": "viewport"})
    return _row(
        "Mobile-Friendly", P if meta else F, "viewport meta " + ("present." if meta else "missing.")
    )


def _image_optimization(lh) -> TechCheck:
    scores = [
        _audit(lh, a)
        for a in ("modern-image-formats", "uses-optimized-images", "uses-responsive-images")
    ]
    scores = [s for s in scores if s is not None]
    if not scores:
        return _row("Image Optimization", U, "Not measured by Lighthouse.", source="lighthouse")
    avg = sum(scores) / len(scores)
    return _row(
        "Image Optimization",
        P if avg >= 0.9 else W,
        f"image audits avg {avg:.2f}.",
        source="lighthouse",
    )


def _cookie_privacy(html, soup) -> TechCheck:
    cmps = [
        c for c in ("onetrust", "cookiebot", "cookieyes", "osano", "termly") if c in html.lower()
    ]
    if soup.find("a", href=lambda h: h and "privacy" in h.lower()):
        return _row(
            "Cookie/Privacy",
            P if cmps else W,
            f"Privacy linked; consent: {cmps[0] if cmps else 'not detected'}.",
        )
    return _row("Cookie/Privacy", W, "No privacy policy link.")


def _checkout(manifest, base) -> TechCheck:
    cart = next((s for s in manifest if s.get("role") == "cart"), None)
    code = cart["status_code"] if cart else None
    if code is None:
        try:
            code = _get(base + "/cart").status_code
        except Exception:
            code = None
    if code and code < 400:
        return _row("Checkout Reachable", P, f"/cart reachable (HTTP {code}).")
    return _row(
        "Checkout Reachable", F, f"/cart returned {code}. Interpretation depends on commerce model."
    )


def run_tech_checks(slug: str, base: str) -> list[TechCheck]:
    base = base.rstrip("/")
    manifest_path = RUNS / slug / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else []
    try:
        html = _get(base).text
    except Exception:
        html = ""  # homepage unreachable: soup checks degrade rather than crashing the run
    soup = BeautifulSoup(html, "html.parser")
    lh = _psi(base, "mobile")
    lh_desktop = _psi(base, "desktop")

    rows = [
        _ssl(base),
        _https_redirect(base),
        _reachable_xml(base, ["/sitemap.xml", "/sitemap_index.xml"], "Sitemap"),
        _reachable_xml(base, ["/robots.txt"], "Robots.txt"),
        _critical_pages(manifest),
        _meta(lh, soup),
        _structured_data(soup),
        _favicon(soup, base),
        _mobile_friendly(lh, soup),
        _speed(lh, "Page Speed Mobile"),
        _speed(lh_desktop, "Page Speed Desktop"),
        _broken_links(manifest, soup, base),
        _image_optimization(lh),
        _cookie_privacy(html, soup),
        _checkout(manifest, base),
    ]
    out = RUNS / slug
    out.mkdir(parents=True, exist_ok=True)
    (out / "tech_checks.json").write_text(
        json.dumps([r.model_dump(mode="json") for r in rows], indent=2)
    )
    return rows


if __name__ == "__main__":
    import sys

    for row in run_tech_checks(sys.argv[1], sys.argv[2]):
        print(f"  {row.check:24} {row.status.value:11} {row.detail[:60]}")
