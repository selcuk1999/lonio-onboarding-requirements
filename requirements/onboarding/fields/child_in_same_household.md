---
id: child_in_same_household
kind: question
parent_list: children
step: source_tax
order: 32
label: Does this child live in your household?
type: boolean
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [zh_source_tax, child_common_household_other_parent, child_custody_type, child_has_custody, child_mainly_supported, child_shared_custody]
sources: ['S1:child-N__childInSameHousehold']
decisions: []
open_questions: []
---

## What
Whether the child lives in the employee's household (yes / no).

## When we ask
For every child (the calculator asks it for both age groups, S1:child-N__childInSameHousehold).

## When it is required
Always required.

## Depends on
Nothing.

## Who needs it
`zh_source_tax`: "Wohnsitz des Kindes im selben Haushalt?" Yes → "Ja", No → "Nein" (S1:child-N__childInSameHousehold).
