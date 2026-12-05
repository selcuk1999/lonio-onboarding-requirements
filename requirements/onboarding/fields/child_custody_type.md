---
id: child_custody_type
kind: question
parent_list: children
step: source_tax
order: 33
label: Do you share parental custody of this child, or do you have sole custody?
type: enum
options:
- {value: shared, label: Shared custody}
- {value: sole, label: Sole custody}
ask_when: child_group == 'minor' and child_in_same_household == True
required_when: 'true'
depends_on: [child_group, child_in_same_household]
used_by: [zh_source_tax]
sources: ['S1:child-N__parentalCareCustody']
decisions: []
open_questions: []
---

## What
Type of parental custody for a minor child living with the employee.

## When we ask
When the child is a minor and lives in the employee's household (S1:child-N__parentalCareCustody).

## When it is required
Always required when asked.

## Depends on
`child_group`, `child_in_same_household`.

## Who needs it
`zh_source_tax`: "Elterliche Sorge": shared → "Geteiltes Sorgerecht", sole → "Alleiniges Sorgerecht" (S1:child-N__parentalCareCustody).
