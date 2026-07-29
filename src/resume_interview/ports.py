from typing import Protocol

from resume_interview.domain.models import InterviewQuestion, ResumeProfile


class ResumeAnalyzer(Protocol):
    def analyze(self, resume_text: str) -> ResumeProfile: ...


class QuestionGenerator(Protocol):
    def generate(
        self,
        profile: ResumeProfile,
        *,
        target_role: str | None = None,
    ) -> tuple[InterviewQuestion, ...]: ...

