from __future__ import annotations

from harness.grounding import quote_grounded
from schemas import MIN_QUOTE_WORDS, AuditReport, structural_violations


def _result(name: str, passed: bool, detail: str, failures: list[str] | None = None) -> dict:
    return {"name": name, "passed": passed, "detail": detail, "failures": failures or []}


def check_structural(report: AuditReport, index: dict, tech_checks: list[dict]) -> dict:
    violations = structural_violations(report)
    return _result("structural", not violations, f"{len(violations)} violations", violations)


def check_citations(report: AuditReport, index: dict, tech_checks: list[dict]) -> dict:
    fails = [
        f"{e.exp_id}: evidence '{e.evidence}' not in manifest"
        for e in report.experiments
        if e.evidence not in index
    ]
    n = len(report.experiments)
    return _result("citations", not fails, f"{n - len(fails)}/{n} resolve", fails)


def check_proof(report: AuditReport, index: dict, tech_checks: list[dict]) -> dict:
    tech_names = {t["check"].lower() for t in tech_checks}
    fails = []
    for e in report.experiments:
        art = index.get(e.evidence, {})
        proof = e.proof
        if proof.kind == "quote":
            if not quote_grounded(proof.detail, art.get("markdown", "")):
                fails.append(f"{e.exp_id}: quote not found in '{e.evidence}'")
        elif proof.kind == "technical_check":
            if (proof.check or "").lower() not in tech_names:
                fails.append(f"{e.exp_id}: tech check '{proof.check}' not in tech_checks")
        elif proof.kind == "visual_observation" and not art.get("screenshot_path"):
            fails.append(f"{e.exp_id}: visual proof but no screenshot on '{e.evidence}'")
    n = len(report.experiments)
    return _result("proof", not fails, f"{n - len(fails)}/{n} grounded", fails)


def check_substance(report: AuditReport, index: dict, tech_checks: list[dict]) -> dict:
    """Reject well-formed but degenerate content (placeholder strings, copy-paste hypotheses,
    one-word quotes). A floor on substance, not a semantic score; that is the LLM judge's job."""
    fails = []
    seen: dict[str, str] = {}
    for e in report.experiments:
        if len(e.hypothesis.strip()) < 12:
            fails.append(f"{e.exp_id}: hypothesis too thin")
        if len(e.primary_change.strip()) < 8:
            fails.append(f"{e.exp_id}: primary_change too thin")
        if len(e.decision_rule.strip()) < 8:
            fails.append(f"{e.exp_id}: decision_rule too thin")
        if e.proof.kind == "quote" and len(e.proof.detail.split()) < MIN_QUOTE_WORDS:
            fails.append(f"{e.exp_id}: quote proof too short to be evidence")
        key = " ".join(e.hypothesis.lower().split())
        if key in seen:
            fails.append(f"{e.exp_id}: duplicate hypothesis of {seen[key]}")
        else:
            seen[key] = e.exp_id
    return _result("substance", not fails, f"{len(fails)} thin findings", fails)


DETERMINISTIC = [check_structural, check_citations, check_proof, check_substance]


def run_gate(report: AuditReport, index: dict, tech_checks: list[dict]) -> dict:
    results = [check(report, index, tech_checks) for check in DETERMINISTIC]
    return {"passed": all(r["passed"] for r in results), "checks": results}
