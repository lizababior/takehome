from __future__ import annotations

import difflib
import re

from schemas import Experiment


def facts_to_text(facts: dict | None) -> str:
    parts = []
    for k, v in (facts or {}).items():
        if v in (None, [], False, ""):
            continue
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v)
        parts.append(f"{k}: {v}")
    return ". ".join(parts)


def _norm(text: str) -> str:
    return " ".join(text.lower().split())


def quote_grounded(detail: str, corpus: str) -> bool:
    return _norm(detail) in _norm(corpus)


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def snap_quotes(
    experiments: list[Experiment], index: dict[str, str], cutoff: float = 0.6
) -> tuple[int, int]:
    """Snap each paraphrased quote proof to the closest real sentence in its cited artifact text.
    Returns (snapped, unfixable). Unfixable quotes have no near-match and are real fabrications."""
    snapped = unfixable = 0
    for e in experiments:
        if e.proof.kind != "quote":
            continue
        corpus = index.get(e.evidence, "")
        if _norm(e.proof.detail) in _norm(corpus):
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


def ground_quotes(
    experiments: list[Experiment], index: dict[str, str], cutoff: float = 0.6
) -> None:
    """Snap ungrounded quotes to the best matching sentence across all artifacts."""
    for e in experiments:
        if e.proof.kind != "quote" or quote_grounded(e.proof.detail, index.get(e.evidence, "")):
            continue
        targets = [_norm(t) for t in _sentences(e.proof.detail)] or [_norm(e.proof.detail)]
        best_aid, best_sent, best = None, None, 0.0
        for target in targets:
            for aid, corpus in index.items():
                for sentence in _sentences(corpus):
                    r = difflib.SequenceMatcher(None, target, _norm(sentence)).ratio()
                    if r > best:
                        best, best_aid, best_sent = r, aid, sentence
        if best >= cutoff:
            e.evidence, e.proof.detail = best_aid, best_sent
