from __future__ import annotations

import json
from pathlib import Path

from evals.checks import run_gate
from harness.grounding import facts_to_text
from schemas import AuditReport

RUNS = Path("runs")


def load_index(slug: str) -> dict:
    manifest = json.loads((RUNS / slug / "manifest.json").read_text())
    index = {}
    for a in manifest:
        md_path = a.get("markdown_path")
        markdown = Path(md_path).read_text() if md_path and Path(md_path).exists() else ""
        markdown += "\n" + facts_to_text(a.get("extracted_facts") or {})
        index[a["artifact_id"]] = {
            "markdown": markdown,
            "screenshot_path": a.get("screenshot_path"),
        }
    return index


def load_tech_checks(slug: str) -> list[dict]:
    path = RUNS / slug / "tech_checks.json"
    return json.loads(path.read_text()) if path.exists() else []


def score_report(slug: str, audit_path: str) -> dict:
    report = AuditReport.model_validate_json(Path(audit_path).read_text())
    gate = run_gate(report, load_index(slug), load_tech_checks(slug))
    result = {"slug": slug, **gate}
    run_dir = RUNS / slug
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "eval.json").write_text(json.dumps(result, indent=2))
    return result


def render(result: dict) -> None:
    print(f"\n{'=' * 56}\n  eval gate: {result['slug']}\n{'=' * 56}")
    for c in result["checks"]:
        print(f"  [{c['name']:12}] {'PASS' if c['passed'] else 'FAIL'}  {c['detail']}")
        for f in c["failures"]:
            print(f"      - {f}")
    print(f"{'-' * 56}\n  gate: {'PASS' if result['passed'] else 'FAIL'}\n{'=' * 56}")


def pass_at_k(results: list[dict]) -> dict:
    k = len(results)
    passed = sum(1 for r in results if r["passed"])
    return {"k": k, "passed": passed, "pass_rate": round(passed / k, 3) if k else 0.0}


if __name__ == "__main__":
    import sys

    render(score_report(sys.argv[1], sys.argv[2]))
