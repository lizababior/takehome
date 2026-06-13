from __future__ import annotations

import json
import urllib.parse
from pathlib import Path

from schemas import AuditReport, Competitor, Experiment, TechCheck, structural_violations

RUNS = Path("runs")
OUT = Path("sample_output")


def _cell(text: str) -> str:
    return " ".join(text.split()).strip().replace("|", r"\|")


def _domain(value: str) -> str:
    parsed = urllib.parse.urlparse(value if "://" in value else f"//{value}")
    host = parsed.netloc or parsed.path
    return host.removeprefix("www.").rstrip("/")


def render(r: AuditReport, artifacts: dict) -> str:
    lines = [
        f"# Qosmic audit: {r.store}",
        "",
        f"**Commerce model:** {r.commerce_model.value}",
        "",
        "## Executive summary",
        "",
        r.executive_summary,
        "",
        "## Proposed experiments",
        "",
    ]
    for e in r.experiments:
        art = artifacts.get(e.evidence, {})
        evidence = art.get("screenshot_path") or art.get("url") or "(evidence missing)"
        lines += [
            f"### {e.exp_id} - {e.title}",
            "",
            f"**Pillar:** {e.pillar.value}",
            f"**Affected surface:** {e.surface}",
            f"**URL:** {e.url}",
            f"**Evidence:** `{evidence}`",
            f"**Hypothesis:** {e.hypothesis}",
            f"**Primary change:** {e.primary_change}",
            f"**Primary KPI:** {e.primary_kpi}",
            f"**Decision rule:** {e.decision_rule}",
            f"**Expected lift:** {e.expected_lift}",
            f"**Confidence:** {e.confidence}%",
            "",
        ]
    headers = [
        "Competitor",
        "Domain",
        "Positioning",
        "What they make easier",
        "Store edge",
        "Pattern to adapt",
    ]
    lines += [
        "## Competitor analysis",
        "",
        "| " + " | ".join(headers) + " |",
        "|" + "---|" * len(headers),
    ]
    for c in r.competitors:
        cols = [
            _cell(c.name),
            _domain(c.domain),
            _cell(c.positioning),
            _cell(c.makes_easier),
            _cell(c.store_edge),
            _cell(c.pattern_to_adapt),
        ]
        lines.append("| " + " | ".join(cols) + " |")
    lines += ["", "## Technical checks", "", "| Check | Status | Detail |", "|---|---|---|"]
    for t in r.tech_checks:
        lines.append(f"| {_cell(t.check)} | {t.status.value} | {_cell(t.detail)} |")
    return "\n".join(lines)


def assemble(slug: str) -> tuple[AuditReport, list[str]]:
    run = RUNS / slug
    manifest = json.loads((run / "manifest.json").read_text())
    store = manifest[0]["url"] if manifest else slug
    artifacts = {
        a["artifact_id"]: {"screenshot_path": a.get("screenshot_path"), "url": a.get("url")}
        for a in manifest
    }
    reasoning = json.loads((run / "reasoning.json").read_text())
    competitors = json.loads((run / "competitors.json").read_text())
    tech = json.loads((run / "tech_checks.json").read_text())
    report = AuditReport(
        store=store,
        commerce_model=reasoning["commerce_model"],
        executive_summary=reasoning["executive_summary"],
        experiments=[Experiment(**e) for e in reasoning["experiments"]],
        competitors=[Competitor(**c) for c in competitors],
        tech_checks=[TechCheck(**t) for t in tech],
    )
    violations = structural_violations(report)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{slug}_audit.json").write_text(report.model_dump_json(indent=2))
    (OUT / f"{slug}_audit.md").write_text(render(report, artifacts))
    return report, violations


if __name__ == "__main__":
    import sys

    _, v = assemble(sys.argv[1])
    print(f"assembled {sys.argv[1]}; structural violations: {v or 'none'}")
