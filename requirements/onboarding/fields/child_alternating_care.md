---
id: child_alternating_care
kind: question
parent_list: children
step: source_tax
order: 37
label: Do you and the other parent take turns looking after this child (alternating care)?
type: boolean
ask_when: child_group == 'minor' and ((child_custody_type == 'shared' and child_common_household_other_parent == False) or child_shared_custody == True or child_has_custody == True)
required_when: 'true'
depends_on: [child_group, child_custody_type, child_has_custody, child_shared_custody, child_common_household_other_parent]
used_by: [zh_source_tax, child_main_financial_contributor]
sources: ['S1:child-N__alternatingCustody']
decisions: []
open_questions: []
---

## What
Whether there is alternating care of a minor child (yes / no).

## When we ask
When the child is a minor and either (lives with the employee, custody is shared and the parents do not live together) or (lives elsewhere and the employee shares custody / has custody) (S1:child-N__alternatingCustody).

## When it is required
Always required when asked.

## Depends on
`child_group`, `child_custody_type`, `child_common_household_other_parent`, `child_shared_custody`, `child_has_custody`.

## Who needs it
`zh_source_tax`: "Alternierende Obhut?" Yes → "Ja", No → "Nein" (S1:child-N__alternatingCustody).
