---
id: residence_certificate_provided
kind: question
step: source_tax
order: 41
label: Have you already provided a certificate of residence (Ansässigkeitsbescheinigung)?
help: If you do not have it yet, answer No. HR will update your source tax when you bring it.
type: boolean
ask_when: source_tax_liable and residence_country_group == 'DE' and daily_return_germany == True
required_when: 'true'
depends_on: [residence_country_group, source_tax_liable, daily_return_germany]
used_by: [zh_source_tax, hr_employer]
sources: ['S1:centerOfLife__gre1_gre2', 'S1:leaf:212', 'S1:leaf:213', 'S3:T-50']
decisions: [D-19]
open_questions: []
---

## What
Whether a German resident who returns daily has already provided the certificate of residence (yes / no). "Not yet" is answered No (D-19).

## When we ask
When the employee is liable, lives in Germany and returns home every day (S1:centerOfLife__gre1_gre2).

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `residence_country_group`, `daily_return_germany`.

## Who needs it
- `zh_source_tax`: "Ansässigkeitsbescheinigung beigebracht?" Yes → "Ja", No → "Nein" (S1:centerOfLife__gre1_gre2). "Ja" leads to the Germany tariff (S1:leaf:212 "Tarif: L0N"), "Nein" to the normal tariff (S1:leaf:213 "Tarif: A0N").
- `hr_employer`: if No, HR gets the task to re-run the calculator when the certificate arrives (D-19).
