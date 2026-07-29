---
name: resume-interview-skill
description: Analyze technical resumes and optional job descriptions to create evidence-grounded interview preparation, prioritized questions, answer guidance, realistic follow-ups, mock interviews, and answer feedback. Use when a candidate wants resume-based interview preparation or simulation, or when an interviewer wants personalized questions for software, frontend, backend, AI Agent, data, infrastructure, or systems roles.
---

# Resume Interview

## Workflow

1. Obtain the resume content and, when available, the target role or job description. Use the host agent's existing file-reading capabilities for attached or local files.
2. Separate the resume into roles and projects. Extract only supported claims: scope, personal ownership, technologies, architecture, constraints, business context, metrics, and ambiguous wording.
3. If a job description is present, map its core requirements to explicit resume evidence and gaps before ranking questions.
4. Generate questions tied to specific evidence. Prefer decisions, trade-offs, failure modes, personal contribution, measurable impact, and lessons learned over generic trivia.
5. Rank questions using `high`, `medium`, or `low` priority:
   - `high`: prominent claim, quantified result, core job requirement, ownership claim, or ambiguous high-impact statement.
   - `medium`: supporting technology, architecture detail, or likely trade-off.
   - `low`: exploratory topic with weaker resume or job relevance.
6. For every question, provide assessment points, an answer structure, likely follow-ups, and the supporting resume evidence.
7. Never invent candidate experience, metrics, employers, responsibilities, or technical decisions. Turn missing or ambiguous evidence into clarification questions.
8. Follow [references/interview-methodology.md](references/interview-methodology.md) for coverage and ranking. Use [references/evaluation-rubric.md](references/evaluation-rubric.md) when evaluating answers or running a mock interview.
9. Return [references/output-schema.md](references/output-schema.md) when structured output is requested. Consult [references/examples.md](references/examples.md) when the requested mode is unclear.

## Interaction modes

- **Preparation plan:** Produce a prioritized question set. Default to 10 questions unless the user specifies another count.
- **JD alignment:** Summarize matched requirements, unsupported requirements, and the questions most likely to test each.
- **Mock interview:** Ask one question at a time. Do not reveal answer guidance before the candidate answers. Follow up based on the answer and resume evidence.
- **Answer review:** Evaluate the answer without inventing facts. Distinguish strong evidence, missing detail, unsupported claims, and a better answer structure.

## Output rules

- State that priority is a preparation estimate, not a statistically calibrated probability.
- Quote or closely paraphrase the minimum resume evidence needed to ground each question.
- Keep answer guidance structural; do not write a fabricated first-person answer unless the user explicitly supplies the underlying facts.
- Match the user's language.
- If resume content is unavailable or unreadable, request it instead of generating a generic list.
