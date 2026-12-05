---
id: child_group
kind: question
parent_list: children
step: source_tax
order: 31
label: Is this child a minor, or of age and in their first education?
type: enum
options:
- {value: minor, label: A minor}
- {value: adult_in_first_education, label: Of age and in their first education}
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [zh_source_tax, child_alternating_care, child_common_household_other_parent, child_custody_type, child_has_custody, child_mainly_supported, child_shared_custody]
sources: ['S1:child-N__childGroup']
decisions: [D-14]
open_questions: []
---

## What
Age group of the child. Two options; the calculator's third option "weder noch" is not offered because such children are not added at all (D-14).

## When we ask
For every child in the list.

## When it is required
Always required.

## Depends on
Nothing (first question of each child).

## Who needs it
`zh_source_tax`: "Kind minderjährig oder volljährig und in Erstausbildung?": minor → "Minderjährig", adult_in_first_education → "Volljährig und in Erstausbildung" (S1:child-N__childGroup).
