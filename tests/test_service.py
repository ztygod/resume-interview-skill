import pytest

from resume_interview.adapters.heuristic import HeuristicQuestionGenerator, HeuristicResumeAnalyzer
from resume_interview.application.service import InterviewService


def test_generates_ranked_resume_grounded_questions() -> None:
    resume = "主导 React 管理后台性能优化，首屏耗时降低 35%。使用 TypeScript 和 Rust 开发核心模块。"
    service = InterviewService(HeuristicResumeAnalyzer(), HeuristicQuestionGenerator())

    plan = service.create_plan(resume, target_role="前端工程师", limit=3)

    assert len(plan.questions) == 3
    assert plan.questions[0].probability >= plan.questions[-1].probability
    assert {"React", "TypeScript", "Rust"}.issubset(plan.profile.technologies)
    assert all(question.evidence for question in plan.questions)


def test_rejects_empty_resume() -> None:
    service = InterviewService(HeuristicResumeAnalyzer(), HeuristicQuestionGenerator())

    with pytest.raises(ValueError, match="cannot be empty"):
        service.create_plan("  ")

