from __future__ import annotations

import json
import os
from pathlib import Path

from dotenv import load_dotenv

from grounding import facts_to_text, snap_quotes
from llm import llm_structured
from schemas import CommerceModel, Experiment, Pillar

load_dotenv()
RUNS = Path("runs")
PROMPT = Path("harness/prompts/reason.md")

PILLARS = [p.value for p in Pillar]
MODELS = [m.value for m in CommerceModel]
PROOF_KINDS = ["quote", "visual_observation", "technical_check"]


def _evidence_pack(slug: str, cap: int = 300) -> tuple[str, str, list[str], dict[str, str]]:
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


def _schema(artifact_ids: list[str]) -> dict:
    experiment = {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "title": {"type": "string"},
            "pillar": {"type": "string", "enum": PILLARS},
            "surface": {"type": "string"},
            "url": {"type": "string"},
            "evidence": {"type": "string", "enum": artifact_ids},
            "proof": {
                "type": "object",
                "additionalProperties": False,
                "properties": {
                    "kind": {"type": "string", "enum": PROOF_KINDS},
                    "detail": {"type": "string"},
                    "check": {"type": ["string", "null"]},
                },
                "required": ["kind", "detail", "check"],
            },
            "hypothesis": {"type": "string"},
            "primary_change": {"type": "string"},
            "primary_kpi": {"type": "string"},
            "decision_rule": {"type": "string"},
            "expected_lift": {"type": "string"},
            "confidence": {"type": "integer"},
        },
        "required": [
            "title",
            "pillar",
            "surface",
            "url",
            "evidence",
            "proof",
            "hypothesis",
            "primary_change",
            "primary_kpi",
            "decision_rule",
            "expected_lift",
            "confidence",
        ],
    }
    return {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "commerce_model": {"type": "string", "enum": MODELS},
            "executive_summary": {"type": "string"},
            "experiments": {"type": "array", "items": experiment},
        },
        "required": ["commerce_model", "executive_summary", "experiments"],
    }


def reason(slug: str) -> dict:
    store, pack, artifact_ids, index = _evidence_pack(slug)
    data = llm_structured(
        PROMPT.read_text(),
        f"Store: {store}\n\nEVIDENCE PACK:\n{pack}",
        _schema(artifact_ids),
        model=os.environ.get("REASON_MODEL"),
    )
    data["experiments"] = [Experiment(**e) for e in data["experiments"]]
    snap_quotes(data["experiments"], index)
    serialized = {**data, "experiments": [e.model_dump(mode="json") for e in data["experiments"]]}
    (RUNS / slug / "reasoning.json").write_text(json.dumps(serialized, indent=2))
    return data


if __name__ == "__main__":
    import sys

    d = reason(sys.argv[1])
    print(f"model={d['commerce_model']}  experiments={len(d['experiments'])}")
