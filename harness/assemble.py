from __future__ import annotations

import json
from pathlib import Path

from schemas import AuditReport, Competitor, Experiment, TechCheck, structural_violations

RUNS = Path("runs")
OUT = Path("sample_output")


def _store_url(slug: str) -> str:
    manifest = json.loads((RUNS / slug / "manifest.json").read_text())
    return manifest[0]["url"] if manifest else slug


def render(r: AuditReport) -> str:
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
    for i, e in enumerate(r.experiments, 1):
        proof = f"{e.proof.kind}: {e.proof.detail}" + (
            f" (check: {e.proof.check})" if e.proof.check else ""
        )
        lines += [
            f"### {i}. {e.title}  `{e.exp_id}`",
            f"- **Pillar:** {e.pillar.value}",
            f"- **Surface:** {e.surface} ({e.url})",
            f"- **Evidence:** `{e.evidence}`",
            f"- **Proof:** {proof}",
            f"- **Hypothesis:** {e.hypothesis}",
            f"- **Primary change:** {e.primary_change}",
            f"- **Primary KPI:** {e.primary_kpi}",
            f"- **Decision rule:** {e.decision_rule}",
            f"- **Expected lift:** {e.expected_lift}  **Confidence:** {e.confidence}%",
            "",
        ]
    lines += [
        "## Competitor analysis",
        "",
        "| Competitor | Domain | Positioning | Makes easier | Store edge | Pattern to adapt |",
        "|---|---|---|---|---|---|",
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
    reasoning = json.loads((run / "reasoning.json").read_text())
    competitors = json.loads((run / "competitors.json").read_text())
    tech = json.loads((run / "tech_checks.json").read_text())
    report = AuditReport(
        store=_store_url(slug),
        commerce_model=reasoning["commerce_model"],
        executive_summary=reasoning["executive_summary"],
        experiments=[Experiment(**e) for e in reasoning["experiments"]],
        competitors=[Competitor(**c) for c in competitors],
        tech_checks=[TechCheck(**t) for t in tech],
    )
    violations = structural_violations(report)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{slug}_audit.json").write_text(report.model_dump_json(indent=2))
    (OUT / f"{slug}_audit.md").write_text(render(report))
    return report, violations


if __name__ == "__main__":
    import sys

    _, v = assemble(sys.argv[1])
    print(f"assembled {sys.argv[1]}; structural violations: {v or 'none'}")
