# Requirements format (the contract)

This file defines how a requirements package is written. It is the contract
between the requirements pipeline (which writes the package) and the build
agents (which read it). The `lint` check enforces every MUST below.

The format is process-agnostic: onboarding is the first process. The next process
(e.g. offboarding, change of address) gets its own folder `requirements/<process>/`
with the same structure.

## 1. Package layout

```
requirements/<process>/
  README.md              entry point for build agents: purpose, reading order, index (generated)
  process.md             steps, their order and entry conditions, completion criteria
  fields/<id>.md         one file per question the person answers           kind: question
  derived/<id>.md        one file per value we compute, never ask           kind: derived
  notices/<id>.md        one file per text we show without asking anything   kind: notice
  outputs/<consumer>.md  how answers map to each consumer (portal, calculator, HR)
  decisions.md           product decisions taken (D-xx), with reason and source
  open-questions.md      what is not known (OQ-xx), with the interim behaviour to build now
  out-of-scope.md        what was raised and deliberately excluded (X-xx), with proof
  scenarios.yaml         executable acceptance tests (personas from the sources + edge cases)
```

## 2. Item files (fields, derived, notices)

Every item file = YAML front matter (machine truth) + Markdown body (explanation).
If the two ever disagree, the front matter wins and lint should be extended to catch it.

### Front matter keys

| Key | Required | Meaning |
|---|---|---|
| `id` | MUST | snake_case, unique across the package, equal to the file name |
| `kind` | MUST | `question` · `derived` · `notice` |
| `step` | question, notice | id of a step in `process.md` |
| `order` | question, notice | integer; display order inside the step |
| `label` | question, notice | exact English text shown to the employee |
| `help` | optional | helper text shown under the input |
| `type` | question, derived | `string` · `date` · `boolean` · `enum` · `country` · `integer` · `list` |
| `options` | if `type: enum` | list of `{value, label}`; `value` is what expressions compare against |
| `item_fields` | if `type: list` | ids of the questions asked once per list entry (e.g. per child) |
| `format` | optional | input/display format, e.g. `DD.MM.YYYY` |
| `validation` | optional | list of rules, each `{rule, message}`; `rule` is an expression on `value` |
| `ask_when` | MUST (question, notice) | expression; `"true"` = always asked |
| `required_when` | MUST (question) | expression evaluated **only when asked**; `"true"` = may never be left empty |
| `compute` | MUST (derived) | expression or reference to a rule section in the body (`see: <heading>`) |
| `depends_on` | MUST | every id the expressions above read (lint checks this is complete and exact) |
| `used_by` | MUST | list of consumers: `pension_fund`, `zh_source_tax`, `hr_employer`, or another item id |
| `sources` | MUST | list of evidence refs (see §4). At least one, unless `decisions` is non-empty |
| `decisions` | optional | ids from `decisions.md` that shaped this item |
| `open_questions` | optional | ids from `open-questions.md` that affect this item |

### Body sections (in this order)

1. `## What` — what we collect and in which form, in one or two sentences.
2. `## When we ask` — plain-language version of `ask_when`.
3. `## When it is required` — plain-language version of `required_when`; say explicitly when it may be left empty.
4. `## Depends on` — which answers or rules, and why.
5. `## Who needs it` — consumer, and what they do with it, with source refs.
6. `## Edge cases` — optional.

These five headings answer the five questions of the brief: What? When do we ask?
When is it required? What does it depend on? Who needs it?

## 3. Expression language

Conditions are small Python-style boolean expressions so that scripts can evaluate them.

- Names are item ids. A question that was not asked has the value `None`.
- Literals: `'text'`, numbers, `true`/`false` (also `True`/`False`), `None`.
- Operators: `and`, `or`, `not`, `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `not in`, tuples `('a', 'b')`.
- Conditional value: `a if condition else b`. Lookup table: `{'single': 'Single', 'married': 'Married'}[civil_status]`.
- `+` and `-` on numbers and strings.
- Functions: `asked(id)` (the question is currently shown), `day(d)`, `month(d)`, `year(d)`,
  `first_day_of_next_month(d)` for dates (ISO `YYYY-MM-DD` internally), `format_date(d)` → `DD.MM.YYYY`, `len(list)`.
- Nothing else. No assignment, no attribute access, no other function calls.
- Inside a list entry (e.g. per child), names refer to that entry's item fields first, then to top-level items.

Example: `ask_when: "lives_in_switzerland and not is_swiss and residence_permit != 'C'"`

## 4. Evidence references

Every claim points to stable evidence produced by the ingest stage:

| Ref | Points to |
|---|---|
| `S1:<question-name>` | a question of the Zürich calculator, by its form name, in `sources/S1-zh-calculator/questions.md` |
| `S1:leaf:<n>` | a calculator end state (result) in `sources/S1-zh-calculator/tree.md` |
| `S2:P-0n` / `S2:P-0n.<field>` | a pension-portal screenshot, or a field on it, in `sources/S2-pension-portal/screens.md` |
| `S3:T-nn` | a turn of the HR meeting, in `sources/S3-hr-meeting/turns.md` |
| `D-nn` | a product decision in `decisions.md` (used when no source states it) |

A requirement with no source and no decision is invention, and lint fails it.

## 5. Decisions, open questions, out of scope

Each entry in these files is a level-3 heading `### D-01 — <title>` (or `OQ-01`, `X-01`)
followed by a fixed key list:

```
- **Status:** decided | proposed | open | excluded
- **Context:** what the sources say, with refs
- **Decision / Interim behaviour / Reason for exclusion:** ...
- **Affects:** item ids
- **Sources:** refs
```

Every open question MUST state an interim behaviour, so that engineering is never
blocked: the build is complete, and resolving the question later is a contained change.

## 6. Scenarios

`scenarios.yaml` lists personas. Each has `answers` (question id → value) and
`expect` (any item id → value, plus `asked: [...]` and `not_asked: [...]`).
Personas come from the sources where possible (Julia, Maria, Tomás, Stefan, Daniel, ...),
each with a `sources` list. `pipeline/checks/run_scenarios.py` evaluates them.
