---
id: daily_return_germany
kind: question
step: source_tax
order: 40
label: Do you return to your home in Germany every day after work?
type: boolean
ask_when: source_tax_liable and residence_country_group == 'DE'
required_when: 'true'
depends_on: [residence_country_group, source_tax_liable]
used_by: [zh_source_tax, daily_return_reasonable, residence_certificate_provided]
sources: ['S1:centerOfLife__dailyReturnToGermany', 'S3:T-48', 'S3:T-50']
decisions: []
open_questions: []
---

## What
Whether an employee living in Germany returns home every day (yes / no).

## When we ask
When the employee is liable to source tax and lives in Germany (S1:centerOfLife__dailyReturnToGermany).

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `residence_country_group`.

## Who needs it
`zh_source_tax`: "Tägliche Rückkehr an den Hauptwohnsitz in Deutschland?" Yes → "Ja", No → "Nein" (S1:centerOfLife__dailyReturnToGermany). Anna: "Germany has its own forms" (S3:T-50).

## Edge cases
Stefan lives in Konstanz (S3:T-48).
