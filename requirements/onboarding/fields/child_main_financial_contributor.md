---
id: child_main_financial_contributor
kind: question
parent_list: children
step: source_tax
order: 38
label: Who contributes more to this child's maintenance?
type: enum
options:
- {value: me, label: I do}
- {value: other_parent, label: The other parent}
ask_when: child_alternating_care == True or (child_common_household_other_parent == True and tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet')
required_when: 'true'
depends_on: [tax_civil_status, child_common_household_other_parent, child_alternating_care]
used_by: [zh_source_tax]
sources: ['S1:child-N__mainFinancialContributor']
decisions: []
open_questions: []
---

## What
Which parent makes the larger financial contribution to the child's maintenance.

## When we ask
When there is alternating care, or when the employee lives with the child and the other parent and is in the calculator group "Ledig, Geschieden, Getrennt, Verwitwet" (S1:child-N__mainFinancialContributor).

## When it is required
Always required when asked.

## Depends on
`child_alternating_care`, `child_common_household_other_parent`, `tax_civil_status`.

## Who needs it
`zh_source_tax`: "Wer leistet den grösseren finanziellen Beitrag an den Unterhalt des Kindes?": me → "Quellensteuerpflichtige Person", other_parent → "Anderer Elternteil" (S1:child-N__mainFinancialContributor).
