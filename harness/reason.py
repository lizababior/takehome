from __future__ import annotations

import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from pydantic import ValidationError

from harness.evidence import build_evidence_pack
from harness.grounding import snap_quotes
from llm import llm_structured
from schemas import CommerceModel, Experiment, Pillar

load_dotenv()
RUNS = Path("runs")
PROMPT = Path("harness/prompts/reason.md")
WRITING = Path("harness/prompts/writing.md")

PILLARS = [p.value for p in Pillar]
MODELS = [m.value for m in CommerceModel]
PROOF_KINDS = ["quote", "visual_observation", "technical_check"]
LIFT = re.compile(r"[+-]?\d+(-\d+)?%")
NEG_CUE = re.compile(r"\b(drop|down|decreas|declin|reduc|lower|loss|lose|fewer|less)", re.I)


def experiment_object(artifact_ids: list[str]) -> dict:
    return {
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


def normalize_experiments(raw: list[dict]) -> list[Experiment]:
    return _experiments(raw)


def _schema(artifact_ids: list[str]) -> dict:
    experiment = experiment_object(artifact_ids)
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


def _experiments(raw: list[dict]) -> list[Experiment]:
    out = []
    for e in raw:
        text = str(e.get("expected_lift", ""))
        m = LIFT.search(text)
        if m:
            tok = m.group(0)  # extract the % range from any trailing prose
            if not tok.startswith(("+", "-")) and NEG_CUE.search(text):
                tok = "-" + tok  # a worded decline ("drops 5%") is a negative lift
            e["expected_lift"] = tok
        try:
            out.append(Experiment(**e))
        except ValidationError:
            continue  # drop a malformed experiment; the structural gate flags the gap for repair
    return out


def reason(slug: str) -> dict:
    store, pack, artifact_ids, index = build_evidence_pack(slug)
    data = llm_structured(
        PROMPT.read_text() + "\n\n" + WRITING.read_text(),
        f"Store: {store}\n\nEVIDENCE PACK:\n{pack}",
        _schema(artifact_ids),
        model=os.environ.get("REASON_MODEL"),
    )
    data["experiments"] = _experiments(data["experiments"])
    snap_quotes(data["experiments"], index)
    serialized = {**data, "experiments": [e.model_dump(mode="json") for e in data["experiments"]]}
    (RUNS / slug / "reasoning.json").write_text(json.dumps(serialized, indent=2))
    return data


if __name__ == "__main__":
    import sys

    d = reason(sys.argv[1])
    print(f"model={d['commerce_model']}  experiments={len(d['experiments'])}")
