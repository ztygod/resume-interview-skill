# Output schema

Each generated item contains:

| Field | Type | Meaning |
| --- | --- | --- |
| `question` | string | Resume-grounded interview question |
| `probability` | number | Prioritization score from 0 to 1 |
| `likelihood` | `high`, `medium`, `low` | Human-readable probability band |
| `assessment_points` | string array | What the interviewer evaluates |
| `answer_guidance` | string array | Recommended answer structure, not a fabricated answer |
| `follow_ups` | string array | Likely deeper questions |
| `evidence` | string array | Resume excerpts or detected claims supporting the question |
| `category` | string | Project, technology, business, ownership, or impact |

The top-level object contains `profile` and `questions`. Consumers should ignore unknown fields for forward compatibility.

