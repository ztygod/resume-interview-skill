from dataclasses import dataclass
from os import getenv


@dataclass(frozen=True, slots=True)
class Settings:
    provider: str = "heuristic"
    model: str | None = None
    base_url: str | None = None
    timeout_seconds: int = 30

    @classmethod
    def from_environment(cls) -> "Settings":
        return cls(
            provider=getenv("RESUME_INTERVIEW_PROVIDER", "heuristic"),
            model=getenv("RESUME_INTERVIEW_MODEL") or None,
            base_url=getenv("RESUME_INTERVIEW_BASE_URL") or None,
            timeout_seconds=int(getenv("RESUME_INTERVIEW_TIMEOUT_SECONDS", "30")),
        )

