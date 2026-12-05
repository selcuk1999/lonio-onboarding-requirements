---
id: tax_income_type
kind: derived
type: string
compute: '''Erwerbseinkommen'''
depends_on: []
used_by: [zh_source_tax]
sources: ['S1:incomeType', 'S3:T-12']
decisions: [D-12]
open_questions: []
---

## What
Constant "Erwerbseinkommen" (employment income): a new employee is onboarded for a salary. Never asked.

## Depends on
Nothing (constant, D-12). The replacement-income branch "Ersatzeinkünfte" is out of scope (X-03).

## Who needs it
`zh_source_tax`: the calculator's first question "Für welche Einkünfte möchten Sie den Quellensteuertarif ermitteln?" (S1:incomeType). With this value the calculator asks civil status, confession, partner and children (S1:civilStatus, S1:religiousAffiliation, S1:partnerEmployed, S1:withChildren).
