from __future__ import annotations

import re

from resume_interview.domain.models import InterviewQuestion, ResumeProfile

TECHNOLOGIES = (
    "React",
    "Vue",
    "TypeScript",
    "JavaScript",
    "Python",
    "Rust",
    "Node.js",
    "FastAPI",
    "LangChain",
    "LangGraph",
    "MCP",
    "LLM",
    "RAG",
    "Redis",
    "PostgreSQL",
    "Docker",
    "Kubernetes",
)
PROJECT_MARKERS = ("项目", "负责", "主导", "设计", "实现", "开发", "重构", "优化")
BUSINESS_MARKERS = ("用户", "业务", "客户", "营收", "转化", "成本", "效率", "场景")
METRIC_PATTERN = re.compile(
    r"(?:提升|降低|减少|增长|节省|达到|耗时|延迟)?[^，。；\n]{0,20}"
    r"(?:\d+(?:\.\d+)?%|\d+(?:\.\d+)?\s*(?:ms|秒|分钟|万|亿|倍|QPS))",
    re.IGNORECASE,
)


def _sentences(text: str) -> tuple[str, ...]:
    return tuple(part.strip(" \t-*") for part in re.split(r"[。\n；]+", text) if part.strip())


class HeuristicResumeAnalyzer:
    def analyze(self, resume_text: str) -> ResumeProfile:
        sentences = _sentences(resume_text)
        technologies = tuple(
            tech
            for tech in TECHNOLOGIES
            if re.search(rf"(?<!\w){re.escape(tech)}(?!\w)", resume_text, re.I)
        )
        project_evidence = tuple(
            sentence
            for sentence in sentences
            if any(marker in sentence for marker in PROJECT_MARKERS)
        )[:8]
        business_evidence = tuple(
            sentence
            for sentence in sentences
            if any(marker in sentence for marker in BUSINESS_MARKERS)
        )[:6]
        metric_evidence = tuple(
            dict.fromkeys(
                match.group(0).strip() for match in METRIC_PATTERN.finditer(resume_text)
            )
        )

        return ResumeProfile(
            raw_text=resume_text,
            technologies=technologies,
            project_evidence=project_evidence,
            metric_evidence=metric_evidence,
            business_evidence=business_evidence,
        )


class HeuristicQuestionGenerator:
    def generate(
        self,
        profile: ResumeProfile,
        *,
        target_role: str | None = None,
    ) -> tuple[InterviewQuestion, ...]:
        questions: list[InterviewQuestion] = []
        role_hint = f"结合你应聘的{target_role}岗位，" if target_role else ""

        for evidence in profile.project_evidence[:3]:
            questions.append(
                InterviewQuestion(
                    question=f"{role_hint}请展开说明“{evidence}”：你的个人贡献、关键决策和最终结果分别是什么？",
                    probability=0.90,
                    category="project",
                    assessment_points=("项目真实性", "个人边界", "技术决策", "结果复盘"),
                    answer_guidance=(
                        "先交代业务目标和约束",
                        "说明你的职责与关键行动",
                        "用指标证明结果",
                        "补充反思和替代方案",
                    ),
                    follow_ups=("最困难的技术问题是什么？", "如果重做一次，你会改变哪个决策？"),
                    evidence=(evidence,),
                )
            )

        for tech in profile.technologies[:5]:
            questions.append(
                InterviewQuestion(
                    question=f"你在简历中使用了 {tech}。为什么在该场景选择它，替代方案是什么？",
                    probability=0.78,
                    category="technology",
                    assessment_points=("实际使用深度", "选型依据", "权衡能力"),
                    answer_guidance=(
                        "绑定到具体项目而非背概念",
                        "比较至少一个替代方案",
                        "说明收益、成本和边界",
                    ),
                    follow_ups=(
                        f"{tech} 在生产环境中遇到过什么故障？",
                        "如何验证这个选型确实有效？",
                    ),
                    evidence=(tech,),
                )
            )

        for evidence in profile.metric_evidence[:2]:
            questions.append(
                InterviewQuestion(
                    question=f"简历中的结果“{evidence}”是如何定义、采集并归因的？",
                    probability=0.86,
                    category="impact",
                    assessment_points=("指标口径", "数据可信度", "因果归因"),
                    answer_guidance=(
                        "给出基线和统计周期",
                        "说明数据来源与实验方法",
                        "区分相关性和因果性",
                    ),
                    follow_ups=("有没有反向指标或副作用？", "结果在更长周期是否保持？"),
                    evidence=(evidence,),
                )
            )

        if not questions:
            evidence = profile.raw_text.strip()[:120]
            questions.append(
                InterviewQuestion(
                    question="请选一个最能代表你技术能力的项目，说明业务目标、你的职责、技术难点和量化结果。",
                    probability=0.72,
                    category="clarification",
                    assessment_points=("信息完整度", "项目真实性", "表达结构"),
                    answer_guidance=(
                        "按背景、任务、行动、结果组织",
                        "明确个人贡献",
                        "避免编造缺失指标",
                    ),
                    follow_ups=("你的方案与团队其他方案相比优势是什么？", "最大失误是什么？"),
                    evidence=(evidence,) if evidence else (),
                )
            )

        return tuple(questions)
