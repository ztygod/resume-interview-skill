from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any


class Likelihood(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    @classmethod
    def from_probability(cls, probability: float) -> Likelihood:
        if probability >= 0.75:
            return cls.HIGH
        if probability >= 0.45:
            return cls.MEDIUM
        return cls.LOW


@dataclass(frozen=True, slots=True)
class ResumeProfile:
    raw_text: str
    technologies: tuple[str, ...] = ()
    project_evidence: tuple[str, ...] = ()
    metric_evidence: tuple[str, ...] = ()
    business_evidence: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class InterviewQuestion:
    question: str
    probability: float
    category: str
    assessment_points: tuple[str, ...]
    answer_guidance: tuple[str, ...]
    follow_ups: tuple[str, ...]
    evidence: tuple[str, ...]
    likelihood: Likelihood = field(init=False)

    def __post_init__(self) -> None:
        if not 0 <= self.probability <= 1:
            raise ValueError("probability must be between 0 and 1")
        object.__setattr__(self, "likelihood", Likelihood.from_probability(self.probability))


@dataclass(frozen=True, slots=True)
class InterviewPlan:
    profile: ResumeProfile
    questions: tuple[InterviewQuestion, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

