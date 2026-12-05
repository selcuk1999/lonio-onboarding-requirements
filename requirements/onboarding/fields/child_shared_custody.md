---
id: child_shared_custody
kind: question
parent_list: children
step: source_tax
order: 35
label: Do you share parental custody of this child?
type: boolean
ask_when: child_group == 'minor' and child_in_same_household == False and tax_civil_status == 'Verheiratet oder eingetragene Partnerschaft'
required_when: 'true'
depends_on: [tax_civil_status, child_group, child_in_same_household]
used_by: [zh_source_tax, child_alternating_care]
sources: ['S1:child-N__custody', 'S1:child-N__parentalCare']
decisions: []
open_questions: []
---

## What
Whether the employee shares parental custody of a minor child who lives elsewhere (yes / no).

## When we ask
When the child is a minor, does not live in the employee's household, and the employee is married or in a registered partnership (S1:child-N__custody).

## When it is required
Always required when asked.

## Depends on
`child_group`, `child_in_same_household`, `tax_civil_status`.

## Who needs it
`zh_source_tax`: calculator question `child-N__custody`, question text "Geteiltes Sorgerecht", options "Ja" / "Nein": Yes → "Ja", No → "Nein" (S1:child-N__custody).

Note: "Geteiltes Sorgerecht" is also an **option label** of a different calculator question, `child-N__parentalCareCustody` ("Elterliche Sorge", `child_custody_type`). Here it is the question text, and the answer is "Ja" / "Nein".
