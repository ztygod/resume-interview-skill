<div align="center">

<br />

# resume-interview-skill

<img src="assets/hero.png" alt="resume-interview-skill: from resume evidence to personalized technical interview questions" width="100%" />

<h3>Make every interview question traceable to real experience.</h3>

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Compatible-22c55e)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-f43f5e.svg)](LICENSE)
![Pure Skill](https://img.shields.io/badge/Runtime-Pure%20Skill-6366f1)
![No API Key](https://img.shields.io/badge/API%20Key-Not%20Required-0ea5e9)
![No Python](https://img.shields.io/badge/Python-Not%20Required-f59e0b)

**Resume-grounded technical interview preparation for coding agents**

[Capabilities](#capabilities) · [Usage](#usage) · [How it works](#how-it-works) · [Installation](#installation) · [Structure](#project-structure)

**English** · [简体中文](README.zh-CN.md)

</div>

---

## Why this Skill

Generic question banks ask, “How does React work?” Real interviewers follow the evidence:

> Why did you choose React for this project, and what alternatives did you reject?
>
> You reduced load time from 4.2s to 2.1s—how was that measured and attributed?

`resume-interview-skill` extracts evidence from projects, ownership, technology choices,
business impact, and metrics. It turns that evidence into realistic questions without
inventing candidate experience.

---

## Capabilities

| Mode | What it does | Best used for |
| --- | --- | --- |
| **Preparation plan** | Ranks the questions most worth preparing from resume and role evidence | Focused preparation before an interview |
| **JD alignment** | Separates supported, partial, and unsupported job requirements | Finding gaps before applying or interviewing |
| **Mock interview** | Asks one question at a time and follows the candidate's answer | Practicing delivery and technical depth |
| **Answer review** | Reviews context, ownership, depth, trade-offs, evidence, and reflection | Finding claims that will not survive follow-ups |

Each question can include:

- Supporting resume evidence
- Preparation priority
- Assessment points
- Recommended answer structure
- Realistic follow-up questions

> Priority organizes preparation; it is not a statistically calibrated prediction.

---

## Usage

Give the host agent your resume and target role:

```text
Use $resume-interview-skill to analyze my resume for a senior frontend role
and create the 10 questions I should prepare first.
```

Add a job description when available:

```text
Use $resume-interview-skill to compare resume.pdf with jd.md.
Analyze the alignment first, then create an interview preparation plan.
```

Start a mock interview:

```text
Start the mock interview. Ask one question at a time,
and do not reveal answer guidance before I respond.
```

Review an answer:

```text
Review my previous answer. Separate strong evidence from unclear claims,
then give me a stronger answer outline using only facts I provided.
```

### Resume files

The Skill uses the host agent's existing file-reading capabilities. It can analyze PDF,
DOCX, Markdown, or plain-text resumes that the host can access. Scanned, encrypted, or
complex multi-column PDFs may require OCR or a text version.

---

## How it works

```text
Resume + optional job description
              ↓
Extract projects, ownership, technologies, metrics, and ambiguity
              ↓
Map job requirements to explicit resume evidence
              ↓
Generate questions about depth, trade-offs, failure, and impact
              ↓
Preparation plan / mock interview / answer review
```

Three principles guide every response:

1. **Evidence first:** Important questions must trace back to the resume or JD.
2. **Never fabricate:** Missing information becomes a clarification question, not a fact.
3. **Structure over scripts:** The Skill provides answer frameworks without inventing
   first-person experience.

---

## A pure Agent Skill

The project uses the model already provided by Codex, Claude Code, Cursor, or another
compatible host. It requires no:

- Python runtime or local CLI
- OpenAI API key
- `.env` configuration
- Local server
- Second external LLM call

The product is the workflow in [`SKILL.md`](SKILL.md) plus the interview methodology
loaded on demand from [`references/`](references/).

---

## Installation

### One command

```bash
npx skills add ztygod/resume-interview-skill
```

### Manual installation

Clone or download the repository and copy this payload into the host agent's Skill directory:

```text
resume-interview-skill/
├── SKILL.md
├── agents/
└── references/
```

After installation, open a new task and invoke `$resume-interview-skill` explicitly once
to confirm that the host has discovered it.

---

## License

Released under the [MIT License](LICENSE).

---

## Project structure

```text
resume-interview-skill/
├── SKILL.md                         # Trigger, workflow, and behavioral constraints
├── agents/
│   └── openai.yaml                 # Display metadata and default prompt
├── references/
│   ├── interview-methodology.md    # Evidence extraction, coverage, and ranking
│   ├── evaluation-rubric.md        # Mock-interview and answer-review rubric
│   ├── output-schema.md            # Structured output contract
│   └── examples.md                 # Common interaction modes
├── assets/
│   └── hero.png                    # README hero artwork
├── LICENSE                         # MIT License
└── dist/
    └── resume-interview-skill.zip  # Portable pure-Skill archive
```

---

<div align="center">

**Turn one line on a resume into an answer that survives the next three questions.**

If this Skill helps, consider leaving a ⭐.

</div>
