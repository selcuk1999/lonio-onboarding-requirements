---
id: child_common_household_other_parent
kind: question
parent_list: children
step: source_tax
order: 36
label: Do you live in the same household as this child's other parent?
type: boolean
ask_when: child_in_same_household == True and (child_group == 'adult_in_first_education' or child_custody_type == 'shared')
required_when: 'true'
depends_on: [child_group, child_in_same_household, child_custody_type]
used_by: [zh_source_tax, child_alternating_care, child_main_financial_contributor, child_mainly_supported]
sources: ['S1:child-N__household']
decisions: []
open_questions: []
---

## What
Whether the employee lives together with the child's other parent (yes / no).

## When we ask
When the child lives in the employee's household and is either of age in first education, or a minor with shared custody (S1:child-N__household).

## When it is required
Always required when asked.

## Depends on
`child_in_same_household`, `child_group`, `child_custody_type`.

## Who needs it
`zh_source_tax`: "Gemeinsamer Haushalt mit dem anderen Elternteil?" Yes → "Ja", No → "Nein" (S1:child-N__household).
