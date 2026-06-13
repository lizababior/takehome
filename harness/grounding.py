from __future__ import annotations

import difflib
import re
from pathlib import Path

from schemas import Experiment


def facts_to_text(facts: dict | None) -> str:
    parts = []
    for k, v in (facts or {}).items():
        if v is None or v is False or v == [] or v == "":
            continue  # keep numeric 0 (a real "0 reviews" signal); drop only empties/False
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v)
        parts.append(f"{k}: {v}")
    return ". ".join(parts)


def artifact_text(a: dict) -> str:
    """Searchable text for one manifest artifact: page markdown plus extracted facts.
    The single source both the evidence pack and the eval gate use, so grounding cannot drift."""
    path = a.get("markdown_path")
    md = Path(path).read_text() if path and Path(path).exists() else ""
    return md + "\n" + facts_to_text(a.get("extracted_facts") or {})


def corpus_index(manifest: list[dict]) -> dict[str, str]:
    return {a["artifact_id"]: artifact_text(a) for a in manifest}


def _norm(text: str) -> str:
    # strip punctuation so a real quote grounds despite separator drift (| vs newline vs -)
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def quote_grounded(detail: str, corpus: str) -> bool:
    return _norm(detail) in _norm(corpus)


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def snap_quotes(
    experiments: list[Experiment], index: dict[str, str], cutoff: float = 0.9
) -> tuple[int, int]:
    """Within the CITED artifact only, replace a near-verbatim quote with the exact sentence.
    Cutoff is high so this fixes transcription drift, never manufactures support.
    Returns (snapped, unfixable); unfixable quotes go to the repair loop."""
    snapped = unfixable = 0
    for e in experiments:
        if e.proof.kind != "quote":
            continue
        corpus = index.get(e.evidence, "")
        if quote_grounded(e.proof.detail, corpus):
            continue
        target = _norm(e.proof.detail)
        best, ratio = None, 0.0
        for sentence in _sentences(corpus):
            r = difflib.SequenceMatcher(None, target, _norm(sentence)).ratio()
            if r > ratio:
                best, ratio = sentence, r
        if best and ratio >= cutoff:
            e.proof.detail = best
            snapped += 1
        else:
            unfixable += 1
    return snapped, unfixable


def reanchor_quotes(experiments: list, index: dict[str, str]) -> None:
    """Re-point a quote's evidence to whichever artifact contains it VERBATIM.
    Never re-points on a fuzzy match and never rewrites the quote, so it cannot fake grounding.
    Accepts either Experiment objects or raw dicts (the repair loop works on dicts)."""
    for e in experiments:
        is_dict = isinstance(e, dict)
        kind = e["proof"]["kind"] if is_dict else e.proof.kind
        detail = e["proof"]["detail"] if is_dict else e.proof.detail
        evidence = e["evidence"] if is_dict else e.evidence
        if kind != "quote" or quote_grounded(detail, index.get(evidence, "")):
            continue
        for aid, corpus in index.items():
            if quote_grounded(detail, corpus):
                if is_dict:
                    e["evidence"] = aid
                else:
                    e.evidence = aid
                break
