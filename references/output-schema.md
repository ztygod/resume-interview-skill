# Output schema

Use this schema when the user requests structured output. Omit `jd_alignment` when no job
description is provided.

## Top-level object

| Field | Type | Meaning |
| --- | --- | --- |
| `target_role` | string or null | Requested role |
| `summary` | string | Short evidence-grounded preparation summary |
| `jd_alignment` | object or null | Matched requirements and evidence gaps |
| `questions` | array | Prioritized interview questions |
| `caveat` | string | Priority is an estimate, not a calibrated probability |

## Question object

| Field | Type | Meaning |
| --- | --- | --- |
| `question` | string | Resume-grounded interview question |
| `priority` | `high`, `medium`, `low` | Preparation priority |
| `assessment_points` | string array | What the interviewer evaluates |
| `answer_guidance` | string array | Recommended answer structure, not a fabricated answer |
| `follow_ups` | string array | Likely deeper questions |
| `evidence` | string array | Resume excerpts or detected claims supporting the question |
| `category` | string | Project, technology, business, ownership, or impact |

Consumers should ignore unknown fields for forward compatibility.
