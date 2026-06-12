from __future__ import annotations

from schemas import AuditReport, structural_violations


def _result(name: str, passed: bool, detail: str, failures: list[str] | None = None) -> dict:
    return {"name": name, "passed": passed, "detail": detail, "failures": failures or []}


def _norm(text: str) -> str:
    return " ".join(text.lower().split())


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
            if _norm(proof.detail) not in _norm(art.get("markdown", "")):
                fails.append(f"{e.exp_id}: quote not found in '{e.evidence}'")
        elif proof.kind == "technical_check":
            if (proof.check or "").lower() not in tech_names:
                fails.append(f"{e.exp_id}: tech check '{proof.check}' not in tech_checks")
        elif proof.kind == "visual_observation" and not art.get("screenshot_path"):
            fails.append(f"{e.exp_id}: visual proof but no screenshot on '{e.evidence}'")
    n = len(report.experiments)
    return _result("proof", not fails, f"{n - len(fails)}/{n} grounded", fails)


DETERMINISTIC = [check_structural, check_citations, check_proof]


def run_gate(report: AuditReport, index: dict, tech_checks: list[dict]) -> dict:
    results = [check(report, index, tech_checks) for check in DETERMINISTIC]
    return {"passed": all(r["passed"] for r in results), "checks": results}
