---
# One file per item: requirements/<process>/{fields|derived|notices}/<id>.md
id: example_question            # = file name
kind: question                  # question | derived | notice
step: s2_personal               # step id from process.md (question, notice)
order: 20                       # order inside the step (question, notice)
label: "Text shown to the employee"
help: "Optional helper text under the input"
type: enum                      # string | date | boolean | enum | country | integer | list
options:                        # enum only; `value` is what expressions compare against
  - {value: a, label: "Option A"}
  - {value: b, label: "Option B"}
format: null                    # e.g. DD.MM.YYYY (input and display)
validation:                     # optional; `value` is the answer
  - {rule: "value != 'b' or other_item == true", message: "Error text shown"}
ask_when: "true"                # expression (SPEC_FORMAT §3); "true" = everyone
required_when: "true"           # evaluated only when asked; "true" = cannot be left empty
depends_on: []                  # exactly the ids read by ask_when / required_when / validation / compute
used_by: [pension_fund]         # consumers or item ids that read this
sources: [S2:P-03.civil_status, S3:T-32]
decisions: []
open_questions: []
# derived only:   compute: "expression"
# list item only: parent_list: <id of the list question>
---

## What
What we collect and in which form.

## When we ask
Plain-language version of `ask_when`.

## When it is required
Plain-language version of `required_when`. Say when it may be left empty.

## Depends on
Which answers or rules, and why.

## Who needs it
Consumer, what they do with it, evidence.

## Edge cases
Optional.
