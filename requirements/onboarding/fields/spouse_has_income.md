---
id: spouse_has_income
kind: question
step: source_tax
order: 20
label: Does your spouse or registered partner have a job or receive replacement income?
type: boolean
ask_when: source_tax_liable and civil_status in ('married', 'registered_partnership')
required_when: 'true'
depends_on: [civil_status, source_tax_liable]
used_by: [zh_source_tax]
sources: ['S1:partnerEmployed', 'S3:T-44', 'S1:leaf:47', 'S1:leaf:60']
decisions: []
open_questions: []
---

## What
Whether the spouse or registered partner works or receives replacement income (yes / no).

## When we ask
When the employee is liable to source tax and is married or in a registered partnership (the calculator asks it only for "Verheiratet oder eingetragene Partnerschaft", S1:partnerEmployed).

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `civil_status`.

## Who needs it
`zh_source_tax`: "Ist der Ehegatte / eingetragene Partner erwerbstätig oder bezieht er/sie Ersatzeinkünfte?" Yes → "Ja", No → "Nein" (S1:partnerEmployed). "Whether the husband or wife works" (S3:T-44). It decides tariff C (S1:leaf:47) vs B (S1:leaf:60).
