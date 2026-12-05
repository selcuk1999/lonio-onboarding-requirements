---
id: daily_return_reasonable
kind: question
step: source_tax
order: 42
label: Is your home less than 100 km away by road, so that going home every day would in principle be reasonable?
type: boolean
ask_when: source_tax_liable and residence_country_group == 'DE' and daily_return_germany == False
required_when: 'true'
depends_on: [residence_country_group, source_tax_liable, daily_return_germany]
used_by: [zh_source_tax, proof_non_return_days_over_60]
sources: ['S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable']
decisions: []
open_questions: []
---

## What
Whether a daily return home would in principle be reasonable (less than 100 km by road) for a German resident who does not return daily (yes / no). Not derivable: we have no workplace address and no distance rule.

## When we ask
When the employee is liable, lives in Germany and does not return home every day.

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `residence_country_group`, `daily_return_germany`.

## Who needs it
`zh_source_tax`: "Tägliche Rückkehr grundsätzlich zumutbar (weniger als 100km Fahrdistanz)?" Yes → "Ja", No → "Nein" (S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable).
