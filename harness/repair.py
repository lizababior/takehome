from __future__ import annotations

import json
import os
from pathlib import Path

from dotenv import load_dotenv

from harness.evidence import build_evidence_pack
from harness.grounding import quote_grounded, reanchor_quotes
from harness.reason import experiment_object, normalize_experiments
from llm import llm_structured
from schemas import MIN_QUOTE_WORDS

load_dotenv()
RUNS = Path("runs")

REPAIR_PROMPT = """You are repairing experiments whose proof is not grounded in captured evidence.
You are given the full EVIDENCE PACK and the FAILING EXPERIMENTS.
For each failing experiment return a corrected one genuinely supported by an artifact:
- prefer kind "quote" with detail copied VERBATIM from that artifact's content,
- use "visual_observation" only for something visible you cannot quote,
- use "technical_check" only for a real check.
Keep the same pillar. Keep the rest of the experiment if you can ground it. If the claim cannot be
grounded on ANY artifact, REPLACE it with a different, grounded experiment for the same pillar (you
may change title, surface, evidence, hypothesis, primary_change). Never invent.
Return experiments in the SAME order, one per failing item.
Return JSON {"experiments":[ ... ]}."""


def _tech_names(slug: str) -> set[str]:
    path = RUNS / slug / "tech_checks.json"
    return {t["check"].lower() for t in json.loads(path.read_text())} if path.exists() else set()


def _grounded(e: dict, index: dict, tech_names: set[str]) -> bool:
    proof = e["proof"]
    if proof["kind"] == "quote":
        if len(proof["detail"].split()) < MIN_QUOTE_WORDS:
            return False  # a one or two word quote is too thin; re-ask for real evidence
        return quote_grounded(proof["detail"], index.get(e["evidence"], ""))
    if proof["kind"] == "technical_check":
        return (proof.get("check") or "").lower() in tech_names
    return True  # visual_observation is deferred to the vision judge, not failed by the gate


def repair(slug: str, attempts: int = 2) -> dict:
    data = json.loads((RUNS / slug / "reasoning.json").read_text())
    _, pack, artifact_ids, index = build_evidence_pack(slug)
    tech_names = _tech_names(slug)
    exps = data["experiments"]
    schema = {
        "type": "object",
        "additionalProperties": False,
        "properties": {"experiments": {"type": "array", "items": experiment_object(artifact_ids)}},
        "required": ["experiments"],
    }

    for _ in range(attempts):
        reanchor_quotes(exps, index)  # deterministic re-citation before any LLM re-ask
        bad = [i for i, e in enumerate(exps) if not _grounded(e, index, tech_names)]
        if not bad:
            break
        failing = [exps[i] for i in bad]
        user = f"EVIDENCE PACK:\n{pack}\n\nFAILING EXPERIMENTS:\n{json.dumps(failing, indent=2)}"
        fixed = llm_structured(REPAIR_PROMPT, user, schema, model=os.environ.get("REASON_MODEL"))[
            "experiments"
        ]
        for i, f in zip(bad, fixed):
            exps[i] = f

    reanchor_quotes(exps, index)  # anchor any quotes from the final re-ask
    valid = normalize_experiments(exps)
    data["experiments"] = [e.model_dump(mode="json") for e in valid]
    (RUNS / slug / "reasoning.json").write_text(json.dumps(data, indent=2))
    return data


if __name__ == "__main__":
    import sys

    d = repair(sys.argv[1])
    print(f"repaired {sys.argv[1]}: {len(d['experiments'])} experiments")
