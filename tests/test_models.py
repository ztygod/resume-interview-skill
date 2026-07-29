import pytest

from resume_interview.domain.models import InterviewQuestion, Likelihood


def test_probability_derives_likelihood() -> None:
    question = InterviewQuestion(
        question="Why?",
        probability=0.8,
        category="technology",
        assessment_points=("depth",),
        answer_guidance=("context",),
        follow_ups=("trade-off?",),
        evidence=("Rust",),
    )
    assert question.likelihood is Likelihood.HIGH


def test_invalid_probability_is_rejected() -> None:
    with pytest.raises(ValueError, match="between 0 and 1"):
        InterviewQuestion(
            question="Why?",
            probability=1.2,
            category="technology",
            assessment_points=(),
            answer_guidance=(),
            follow_ups=(),
            evidence=(),
        )
