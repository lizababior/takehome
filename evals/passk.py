from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv

from evals.dataset import STORES
from evals.runner import score_report
from harness.assemble import assemble
from harness.competitors import build_competitors
from harness.crawl import crawl_store, store_slug
from harness.reason import reason
from harness.repair import repair
from harness.techchecks import run_tech_checks

load_dotenv()
RUNS = Path("runs")
OUT = Path("sample_output")


def ensure_inputs(slug: str, url: str) -> None:
    run = RUNS / slug
    if not (run / "manifest.json").exists():
        crawl_store(url)
    if not (run / "tech_checks.json").exists():
        run_tech_checks(slug, url)
    if not (run / "competitors.json").exists():
        build_competitors(slug)


def passk(stores: list[dict], k: int = 3) -> dict:
    rows = {}
    for s in stores:
        url = s["url"]
        slug = store_slug(url)
        ensure_inputs(slug, url)
        trials = []
        for _ in range(k):
            reason(slug)
            repair(slug)
            assemble(slug)
            trials.append(score_report(slug, str(OUT / f"{slug}_audit.json"))["passed"])
        rows[slug] = trials
    return rows


def report(rows: dict, k: int) -> None:
    print(f"\n{'=' * 60}\n  pass@{k}  reliability of the audit harness\n{'=' * 60}")
    total = passed = 0
    for slug, trials in rows.items():
        marks = " ".join("PASS" if t else "FAIL" for t in trials)
        print(f"  {slug:22} {sum(trials)}/{len(trials)}   {marks}")
        total += len(trials)
        passed += sum(trials)
    print(f"{'-' * 60}\n  overall pass-rate: {passed}/{total} ({passed / total:.0%})\n{'=' * 60}")


if __name__ == "__main__":
    import sys

    k = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    report(passk(STORES, k), k)
