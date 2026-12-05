---
id: child_mainly_supported
kind: question
parent_list: children
step: source_tax
order: 39
label: Do you pay more than half of this child's maintenance?
type: boolean
ask_when: child_group == 'adult_in_first_education' and (child_in_same_household == False or child_common_household_other_parent == False)
required_when: 'true'
depends_on: [child_group, child_in_same_household, child_common_household_other_parent]
used_by: [zh_source_tax]
sources: ['S1:child-N__financiallySupported']
decisions: []
open_questions: []
---

## What
Whether the employee pays more than 50% of the maintenance of a child of age in first education (yes / no).

## When we ask
When the child is of age and in first education and either does not live in the employee's household, or lives there but the employee does not live with the other parent (S1:child-N__financiallySupported).

## When it is required
Always required when asked.

## Depends on
`child_group`, `child_in_same_household`, `child_common_household_other_parent`.

## Who needs it
`zh_source_tax`: "Wird zur Hauptsache (mehr als 50%) für den Kindsunterhalt aufgekommen?" Yes → "Ja", No → "Nein" (S1:child-N__financiallySupported).
