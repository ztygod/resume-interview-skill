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

**Resume- and local-project-grounded interview preparation for coding agents**

[Capabilities](#capabilities) · [Usage](#usage) · [How it works](#how-it-works) · [Installation](#installation) · [Structure](#project-structure)

**English** · [简体中文](README.zh-CN.md)

</div>

---

## Why this Skill

Generic question banks ask, “How does React work?” Real interviewers follow the evidence:

> Why did you choose React for this project, and what alternatives did you reject?
>
> You reduced load time from 4.2s to 2.1s—how was that measured and attributed?

`resume-interview-skill` extracts evidence from resumes and the current repository's code,
documentation, configuration, and tests. It turns that evidence into realistic questions and
spoken reference answers. By default it does not invent experience; if the candidate explicitly
permits limited internship rehearsal details, it labels them separately from verified facts.

---

## Capabilities

| Mode | What it does | Best used for |
| --- | --- | --- |
| **Preparation plan** | Ranks the questions most worth preparing from resume and role evidence | Focused preparation before an interview |
| **Project Q&A** | Inspects the current repository and creates project-specific questions and spoken answers | Preparing for project deep dives from a local Codex session |
| **JD alignment** | Separates supported, partial, and unsupported job requirements | Finding gaps before applying or interviewing |
| **Mock interview** | Asks one question at a time and follows the candidate's answer | Practicing delivery and technical depth |
| **Answer review** | Reviews context, ownership, depth, trade-offs, evidence, and reflection | Finding claims that will not survive follow-ups |

Each question can include:

- Supporting resume evidence
- Preparation priority
- Assessment points
- Recommended answer structure
- Repository-grounded reference answer
- Missing facts and explicitly permitted internship rehearsal details
- Realistic follow-up questions

Questions and answers use a stable layout: a question-introduction block followed by a one-line
summary, core points, implementation or execution process, and the complete spoken answer. Only
the spoken-answer section expands the full argument.

> Priority organizes preparation; it is not a statistically calibrated prediction.

---

## Usage

Give the host agent your resume and target role:

```text
Use $resume-interview-skill to analyze my resume for a senior frontend role
and create the 10 questions I should prepare first.
```

You can also run Codex directly inside a local project:

```text
Use $resume-interview-skill to inspect the current project and create the 10 project
questions I am most likely to be asked, with spoken reference answers.
```

Explicitly scope any permitted internship rehearsal:

```text
Analyze this project and my resume, then generate questions and answers.
You may add a few plausible rehearsal details to the internship section, but label every
one. Do not invent employers, precise metrics, production incidents, or unsupported ownership.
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
Resume + current project + optional job description
              ↓
Extract code, architecture, ownership, technologies, metrics, and ambiguity
              ↓
Map job requirements to explicit resume evidence
              ↓
Generate questions about depth, trade-offs, failure, and impact
              ↓
Preparation plan / project Q&A / mock interview / answer review
```

Three principles guide every response:

1. **Evidence first:** Important questions must trace back to the resume, repository, or JD.
2. **Separate evidence levels:** Distinguish verified facts, reasonable inferences, permitted
   rehearsal details, and missing information.
3. **Answers that survive follow-ups:** Produce spoken first-person reference answers without
   inventing precise metrics, employer facts, or core ownership.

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
│   ├── project-analysis.md         # Local repository inspection and evidence levels
│   ├── answer-generation.md        # Reference answers and controlled rehearsal rules
│   ├── answer-format.md            # Stable question and four-section answer layout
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
