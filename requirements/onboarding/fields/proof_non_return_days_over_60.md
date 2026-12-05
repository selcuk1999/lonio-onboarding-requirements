---
id: proof_non_return_days_over_60
kind: question
step: source_tax
order: 43
label: Have you already provided proof of more than 60 work-related days this calendar year on which you did not return home?
help: If you have not provided this proof yet, answer No. HR will update your source tax when you bring it.
type: boolean
ask_when: source_tax_liable and residence_country_group == 'DE' and daily_return_reasonable == True
required_when: 'true'
depends_on: [residence_country_group, source_tax_liable, daily_return_reasonable]
used_by: [zh_source_tax, hr_employer]
sources: ['S1:centerOfLife__gre3', 'S1:leaf:356', 'S1:leaf:357', 'S3:T-50']
decisions: [D-19]
open_questions: []
---

## What
Whether proof of more than 60 work-related non-return days in the calendar year has been provided (yes / no). "Not yet" is answered No (D-19).

## When we ask
When the employee is liable, lives in Germany, does not return daily, and a daily return would be reasonable.

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `residence_country_group`, `daily_return_reasonable`.

## Who needs it
- `zh_source_tax`: "Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht?" Yes → "Ja", No → "Nein" (S1:centerOfLife__gre3); "Nein" leads to the Germany tariff (S1:leaf:356 "Tarif: L0N"), "Ja" to the normal one (S1:leaf:357 "Tarif: A0N").
- `hr_employer`: if No, re-run task (D-19).
