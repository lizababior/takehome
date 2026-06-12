from __future__ import annotations

from rich.console import Console

from harness.assemble import assemble
from harness.competitors import build_competitors
from harness.crawl import crawl_store, store_slug
from harness.reason import reason
from harness.repair import repair
from harness.techchecks import run_tech_checks

console = Console()


def run_audit(url: str) -> str:
    base = (url if "://" in url else f"https://{url}").rstrip("/")
    slug = store_slug(base)

    console.rule(f"[bold]{slug}[/bold]  crawl")
    crawl_store(base)
    console.rule(f"[bold]{slug}[/bold]  tech checks")
    run_tech_checks(slug, base)
    console.rule(f"[bold]{slug}[/bold]  competitors")
    build_competitors(slug)
    console.rule(f"[bold]{slug}[/bold]  reason")
    reason(slug)
    console.rule(f"[bold]{slug}[/bold]  repair")
    repair(slug)
    console.rule(f"[bold]{slug}[/bold]  assemble")
    report, violations = assemble(slug)

    console.print(
        f"[green]done[/green] {slug}: {len(report.experiments)} experiments, "
        f"model={report.commerce_model.value}, violations={violations or 'none'}"
    )
    return slug


if __name__ == "__main__":
    import sys

    run_audit(sys.argv[1])
