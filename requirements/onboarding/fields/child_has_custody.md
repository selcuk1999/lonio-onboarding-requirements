---
id: child_has_custody
kind: question
parent_list: children
step: source_tax
order: 34
label: Do you have parental custody of this child?
type: boolean
ask_when: child_group == 'minor' and child_in_same_household == False and tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet'
required_when: 'true'
depends_on: [tax_civil_status, child_group, child_in_same_household]
used_by: [zh_source_tax, child_alternating_care]
sources: ['S1:child-N__parentalCare', 'S1:child-N__custody']
decisions: []
open_questions: []
---

## What
Whether the employee has parental custody of a minor child who lives elsewhere (yes / no).

## When we ask
When the child is a minor, does not live in the employee's household, and the employee is single, separated, divorced or widowed (calculator group "Ledig, Geschieden, Getrennt, Verwitwet", S1:child-N__parentalCare).

## When it is required
Always required when asked.

## Depends on
`child_group`, `child_in_same_household`, `tax_civil_status`.

## Who needs it
`zh_source_tax`: calculator question `child-N__parentalCare`, question text "Elterliche Sorge", options "Ja" / "Nein": Yes → "Ja", No → "Nein" (S1:child-N__parentalCare). The married group gets `child_shared_custody` instead (`child-N__custody`, S1:child-N__custody).

Not to be confused with `child-N__parentalCareCustody` (`child_custody_type`), whose question text is also "Elterliche Sorge" but whose options are "Geteiltes Sorgerecht" / "Alleiniges Sorgerecht"; the two never appear in the same child block (this one only for a child outside the household, that one only for a child in it).
