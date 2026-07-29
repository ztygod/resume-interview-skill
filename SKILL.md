---
name: resume-interview-skill
description: Analyze a technical candidate's resume and generate evidence-grounded, personalized interview questions with likelihood, assessment points, answer guidance, and follow-up questions. Use when preparing or conducting resume-based interviews for software roles such as frontend, AI Agent, backend, or Rust, especially when generic interview question lists are insufficient.
---

# Resume Interview

## Workflow

1. Obtain the resume text and, when available, the target role or job description.
2. Extract only claims supported by the resume: projects, responsibilities, technologies, business context, metrics, and ambiguous statements.
3. Generate questions tied to specific evidence. Prefer implementation decisions, trade-offs, failure modes, personal contribution, and measurable impact over trivia.
4. Assign likelihood as a prioritization estimate:
   - `high`: prominent project claim, quantified result, core technology, or ambiguous high-impact claim.
   - `medium`: supporting technology or likely design trade-off.
   - `low`: useful exploratory topic with weaker evidence.
5. For every question, provide assessment points, an answer structure, and likely follow-ups.
6. Never invent candidate experience. Frame missing evidence as a clarification question.
7. Return the schema documented in [references/output-schema.md](references/output-schema.md) when structured output is requested.

## Optional local MVP

When the Python package is also installed, run
`resume-interview <resume-file> --format json` for deterministic offline analysis.
Do not assume the CLI exists when this Skill was installed as a standalone Agent Skill.
Treat its probability values as heuristics, not calibrated statistics.

When an external model adapter is available, preserve the domain schema and validate model output before returning it.
