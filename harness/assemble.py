from __future__ import annotations

import json
from pathlib import Path

from schemas import AuditReport, Competitor, Experiment, TechCheck, structural_violations

RUNS = Path("runs")
OUT = Path("sample_output")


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
        evidence = art.get("screenshot_path") or art.get("url") or e.evidence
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
        cols = [c.name, c.domain, c.positioning, c.makes_easier, c.store_edge, c.pattern_to_adapt]
        lines.append("| " + " | ".join(cols) + " |")
    lines += ["", "## Technical checks", "", "| Check | Status | Detail |", "|---|---|---|"]
    for t in r.tech_checks:
        lines.append(f"| {t.check} | {t.status.value} | {t.detail} |")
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
