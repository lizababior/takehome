from __future__ import annotations

from schemas import AuditReport, Competitor, Experiment, Pillar, Proof, TechCheck

INDEX = {
    "homepage_home": {
        "markdown": "Welcome. Shop now for ginger. 86 reviews.",
        "screenshot_path": "runs/demo/screenshots/homepage_home.png",
    },
    "product_gin": {
        "markdown": "Add to cart. America's #1 selling ginger candy.",
        "screenshot_path": "runs/demo/screenshots/product_gin.png",
    },
}

TECH_CHECKS = [{"check": "Structured Data", "status": "Warn", "detail": "No JSON-LD"}] + [
    {"check": f"Check {i}", "status": "Pass", "detail": "ok"} for i in range(14)
]

PILLARS = [p.value for p in Pillar]


def _exp(i: int, proof: Proof, evidence: str = "homepage_home") -> Experiment:
    return Experiment(
        title=f"Experiment {i}",
        pillar=PILLARS[i % 5],
        surface="homepage",
        url="https://demo",
        evidence=evidence,
        proof=proof,
        hypothesis="h",
        primary_change=f"change {i}",
        primary_kpi="CTR",
        decision_rule="ship if up",
        expected_lift="+5%",
        confidence=70,
    )


def clean_report() -> AuditReport:
    exps = [_exp(i, Proof(kind="quote", detail="Shop now")) for i in range(8)]
    exps.append(_exp(8, Proof(kind="visual_observation", detail="tiles share an image")))
    exps.append(
        _exp(9, Proof(kind="technical_check", detail="no JSON-LD", check="Structured Data"))
    )
    competitors = [
        Competitor(
            name=f"C{i}",
            domain=f"c{i}.com",
            positioning="p",
            makes_easier="m",
            store_edge="e",
            pattern_to_adapt="a",
        )
        for i in range(3)
    ]
    tech = [
        TechCheck(check=t["check"], status=t["status"], detail=t["detail"]) for t in TECH_CHECKS
    ]
    return AuditReport(
        store="https://demo",
        commerce_model="dtc_transacting",
        executive_summary="summary",
        experiments=exps,
        competitors=competitors,
        tech_checks=tech,
    )


def missing_pillar() -> AuditReport:
    r = clean_report()
    for e in r.experiments:
        if e.pillar == Pillar.aov:
            e.pillar = Pillar.conversion
    return r


def broken_citation() -> AuditReport:
    r = clean_report()
    r.experiments[0].evidence = "does_not_exist"
    return r


def fabricated_quote() -> AuditReport:
    r = clean_report()
    r.experiments[0].proof = Proof(kind="quote", detail="a claim that is not on the page")
    return r


def fabricated_tech() -> AuditReport:
    r = clean_report()
    r.experiments[9].proof = Proof(kind="technical_check", detail="x", check="Nonexistent Check")
    return r
