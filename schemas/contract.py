from __future__ import annotations

import hashlib
import re
from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

N_EXPERIMENTS = 10
MIN_COMPETITORS = 3
MIN_TECH_CHECKS = 15
MAX_VISUAL_PROOFS = 4  # visual_observation is unverified without a vision judge; cap the reliance
MIN_QUOTE_WORDS = 3  # a one or two word substring is not evidence
LIFT_RE = re.compile(r"^[+-]?\d+(-\d+)?%$")


class Pillar(str, Enum):
    conversion = "Conversion"
    aov = "AOV"
    retention = "Retention"
    acquisition = "Acquisition"
    performance = "Performance"


class TechStatus(str, Enum):
    passed = "Pass"
    warn = "Warn"
    fail = "Fail"
    unmeasured = "Unmeasured"


class CommerceModel(str, Enum):
    dtc_transacting = "dtc_transacting"
    retailer_routed = "retailer_routed"
    hybrid = "hybrid"


class Proof(BaseModel):
    kind: Literal["quote", "visual_observation", "technical_check"]
    detail: str
    check: str | None = None  # set only when kind is technical_check


class Artifact(BaseModel):
    artifact_id: str
    role: str
    url: str
    status_code: int | None = None
    screenshot_path: str | None = None
    markdown_path: str | None = None
    extracted_facts: dict = Field(default_factory=dict)


class Experiment(BaseModel):
    exp_id: str = ""
    title: str
    pillar: Pillar
    surface: str
    url: str
    evidence: str  # artifact_id present in the manifest
    proof: Proof
    hypothesis: str
    primary_change: str
    primary_kpi: str
    decision_rule: str
    expected_lift: str
    confidence: int

    @field_validator("confidence")
    @classmethod
    def _confidence_range(cls, v: int) -> int:
        if not 0 <= v <= 100:
            raise ValueError(f"confidence must be 0-100, got {v}")
        return v

    @field_validator("expected_lift")
    @classmethod
    def _lift_format(cls, v: str) -> str:
        s = v.replace(" ", "")
        if not LIFT_RE.match(s):
            raise ValueError(f"expected_lift must look like '+8-14%', got {v!r}")
        return s

    @model_validator(mode="after")
    def _fill_id(self) -> "Experiment":
        if not self.exp_id:
            self.exp_id = exp_id_for(self.title, self.primary_change)
        return self


class TechCheck(BaseModel):
    check: str
    status: TechStatus
    detail: str
    measured: str | None = None
    source: str = "http"  # http | lighthouse | firecrawl | manifest


class Competitor(BaseModel):
    name: str
    domain: str
    positioning: str
    makes_easier: str
    store_edge: str
    pattern_to_adapt: str


class AuditReport(BaseModel):
    store: str
    commerce_model: CommerceModel
    executive_summary: str = Field(min_length=1)
    experiments: list[Experiment]
    competitors: list[Competitor]
    tech_checks: list[TechCheck]

    @model_validator(mode="after")
    def _statuses_to_report(self) -> "AuditReport":
        # the brief's report contract is Pass/Warn/Fail only; Unmeasured is internal
        for t in self.tech_checks:
            t.status = to_report_status(t.status)
        return self


def to_report_status(status: TechStatus) -> TechStatus:
    return TechStatus.warn if status == TechStatus.unmeasured else status


def exp_id_for(title: str, primary_change: str) -> str:
    digest = hashlib.sha1(f"{title}|{primary_change}".encode()).hexdigest()[:12]
    return f"exp-{digest}"


def structural_violations(report: AuditReport) -> list[str]:
    """Structural gate. Returns all violations as a list; field-level errors raise at parse time."""
    out: list[str] = []

    n = len(report.experiments)
    if n != N_EXPERIMENTS:
        out.append(f"expected {N_EXPERIMENTS} experiments, got {n}")

    covered = {e.pillar for e in report.experiments}
    missing = [p.value for p in Pillar if p not in covered]
    if missing:
        out.append(f"missing pillars: {missing}")

    visual = sum(1 for e in report.experiments if e.proof.kind == "visual_observation")
    if visual > MAX_VISUAL_PROOFS:
        out.append(f"too many visual_observation proofs ({visual} > {MAX_VISUAL_PROOFS})")

    ids = [e.exp_id for e in report.experiments]
    if len(set(ids)) != len(ids):
        out.append("duplicate exp_id values")

    if len(report.competitors) < MIN_COMPETITORS:
        out.append(f"need at least {MIN_COMPETITORS} competitors, got {len(report.competitors)}")

    if len(report.tech_checks) < MIN_TECH_CHECKS:
        out.append(f"need at least {MIN_TECH_CHECKS} tech checks, got {len(report.tech_checks)}")

    return out
