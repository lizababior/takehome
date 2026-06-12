from __future__ import annotations

import json
import os
from pathlib import Path

from dotenv import load_dotenv

from grounding import quote_grounded, snap_quotes
from harness.evidence import build_evidence_pack
from harness.reason import experiment_object, normalize_experiments
from llm import llm_structured

load_dotenv()
RUNS = Path("runs")

REPAIR_PROMPT = """You are repairing experiments whose proof is not grounded in the cited artifact.
For each item you are given the experiment and that artifact's captured content. Return a corrected
experiment with the SAME title, pillar, and evidence, but a proof that is genuinely supported:
- prefer kind "quote" whose detail is text copied VERBATIM from the content,
- use "visual_observation" only for something visible you cannot quote,
- use "technical_check" only for a real check.
Never invent. Return the experiments in the SAME order, one per item.
Return JSON {"experiments":[ ... ]}."""


def _tech_names(slug: str) -> set[str]:
    path = RUNS / slug / "tech_checks.json"
    return {t["check"].lower() for t in json.loads(path.read_text())} if path.exists() else set()


def _grounded(e: dict, index: dict, tech_names: set[str]) -> bool:
    proof = e["proof"]
    if proof["kind"] == "quote":
        return quote_grounded(proof["detail"], index.get(e["evidence"], ""))
    if proof["kind"] == "technical_check":
        return (proof.get("check") or "").lower() in tech_names
    return True  # visual_observation is deferred to the vision judge, not failed by the gate


def repair(slug: str, attempts: int = 2) -> dict:
    data = json.loads((RUNS / slug / "reasoning.json").read_text())
    _, _, artifact_ids, index = build_evidence_pack(slug)
    tech_names = _tech_names(slug)
    exps = data["experiments"]
    schema = {
        "type": "object",
        "additionalProperties": False,
        "properties": {"experiments": {"type": "array", "items": experiment_object(artifact_ids)}},
        "required": ["experiments"],
    }

    for _ in range(attempts):
        bad = [i for i, e in enumerate(exps) if not _grounded(e, index, tech_names)]
        if not bad:
            break
        items = [
            {"experiment": exps[i], "artifact_content": index.get(exps[i]["evidence"], "")[:1500]}
            for i in bad
        ]
        fixed = llm_structured(
            REPAIR_PROMPT, json.dumps(items), schema, model=os.environ.get("REASON_MODEL")
        )["experiments"]
        for i, f in zip(bad, fixed):
            exps[i] = f

    valid = normalize_experiments(exps)
    snap_quotes(valid, index)
    data["experiments"] = [e.model_dump(mode="json") for e in valid]
    (RUNS / slug / "reasoning.json").write_text(json.dumps(data, indent=2))
    return data


if __name__ == "__main__":
    import sys

    d = repair(sys.argv[1])
    print(f"repaired {sys.argv[1]}: {len(d['experiments'])} experiments")
