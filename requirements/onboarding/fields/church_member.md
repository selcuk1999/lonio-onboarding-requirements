---
id: church_member
kind: question
step: source_tax
order: 10
label: Are you a member of the Roman Catholic, Christian Catholic or Evangelical Reformed church?
help: Your answer sets your source-tax tariff. We do not ask which church or religion.
type: boolean
ask_when: source_tax_liable
required_when: 'true'
depends_on: [source_tax_liable]
used_by: [zh_source_tax]
sources: ['S1:religiousAffiliation', 'S1:leaf:31', 'S1:leaf:35']
decisions: [D-13]
open_questions: []
---

## What
Whether the employee belongs to one of the three churches the calculator groups together (yes / no). The exact confession is not collected (D-13).

## When we ask
Only when the employee is liable to source tax (`source_tax_liable`).

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`.

## Who needs it
`zh_source_tax`: "Konfession": Yes → "röm.-kath., christ.-kath., evang.-ref.", No → "Keine oder andere" (S1:religiousAffiliation). It decides the tariff suffix Y / N (S1:leaf:31 "Tarif: A0Y" vs S1:leaf:35 "Tarif: A0N").
