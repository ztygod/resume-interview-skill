from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from resume_interview.adapters.heuristic import HeuristicQuestionGenerator, HeuristicResumeAnalyzer
from resume_interview.application.service import InterviewService
from resume_interview.domain.models import InterviewPlan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate resume-grounded interview questions.")
    parser.add_argument("resume", help="UTF-8 resume path, or '-' to read stdin")
    parser.add_argument("--role", help="Target role, for example 'AI Agent Engineer'")
    parser.add_argument("--limit", type=int, default=10, help="Maximum number of questions")
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    return parser


def _read_resume(source: str) -> str:
    if source == "-":
        return sys.stdin.read()
    return Path(source).read_text(encoding="utf-8")


def _to_markdown(plan: InterviewPlan) -> str:
    lines = ["# 个性化面试计划", ""]
    for index, item in enumerate(plan.questions, start=1):
        lines.extend(
            [
                f"## {index}. {item.question}",
                "",
                f"- 出现概率：{item.probability:.0%}（{item.likelihood.value}）",
                f"- 考察点：{'、'.join(item.assessment_points)}",
                f"- 回答思路：{'；'.join(item.answer_guidance)}",
                f"- 可能追问：{'；'.join(item.follow_ups)}",
                f"- 简历依据：{'；'.join(item.evidence)}",
                "",
            ]
        )
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    service = InterviewService(HeuristicResumeAnalyzer(), HeuristicQuestionGenerator())
    try:
        plan = service.create_plan(
            _read_resume(args.resume),
            target_role=args.role,
            limit=args.limit,
        )
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(plan.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(_to_markdown(plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
