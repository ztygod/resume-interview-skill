from resume_interview.domain.models import InterviewPlan
from resume_interview.ports import QuestionGenerator, ResumeAnalyzer


class InterviewService:
    def __init__(self, analyzer: ResumeAnalyzer, generator: QuestionGenerator) -> None:
        self._analyzer = analyzer
        self._generator = generator

    def create_plan(
        self,
        resume_text: str,
        *,
        target_role: str | None = None,
        limit: int = 10,
    ) -> InterviewPlan:
        if not resume_text.strip():
            raise ValueError("resume text cannot be empty")
        if limit < 1:
            raise ValueError("limit must be at least 1")

        profile = self._analyzer.analyze(resume_text)
        questions = self._generator.generate(profile, target_role=target_role)
        ranked = tuple(sorted(questions, key=lambda item: item.probability, reverse=True)[:limit])
        return InterviewPlan(profile=profile, questions=ranked)

