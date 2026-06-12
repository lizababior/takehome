from __future__ import annotations

import json
from pathlib import Path

from harness.grounding import facts_to_text

RUNS = Path("runs")


def build_evidence_pack(slug: str, cap: int = 300) -> tuple[str, str, list[str], dict[str, str]]:
    """Assemble the crawl artifacts into a prompt context. Returns
    (store, pack, artifact_ids, index) where index maps artifact_id -> searchable text."""
    manifest = json.loads((RUNS / slug / "manifest.json").read_text())
    blocks = []
    index = {}
    for a in manifest:
        path = a.get("markdown_path")
        full = Path(path).read_text() if path and Path(path).exists() else ""
        facts = {
            k: v for k, v in (a.get("extracted_facts") or {}).items() if v not in (None, [], False)
        }
        index[a["artifact_id"]] = full + "\n" + facts_to_text(facts)
        md = " ".join(full.split()[:cap]) or "(empty)"
        blocks.append(
            f"## artifact_id: {a['artifact_id']}  [{a['role']}] {a['url']}\n"
            f"http_status: {a.get('status_code')}\n"
            f"screenshot_path: {a.get('screenshot_path')}\n"
            f"extracted_facts: {json.dumps(facts)}\n"
            f"content: {md}"
        )
    pack = "\n\n".join(blocks)

    tech_path = RUNS / slug / "tech_checks.json"
    if tech_path.exists():
        findings = [
            f"- {r['check']}: {r['status']} ({r['detail']})"
            for r in json.loads(tech_path.read_text())
            if r["status"] in ("Warn", "Fail", "Unmeasured")
        ]
        if findings:
            pack += "\n\n## technical-check findings\n" + "\n".join(findings)

    store = manifest[0]["url"] if manifest else slug
    artifact_ids = [a["artifact_id"] for a in manifest]
    return store, pack, artifact_ids, index
