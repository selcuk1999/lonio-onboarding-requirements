---
id: non_return_days_over_45
kind: question
step: source_tax
order: 51
label: Will you have more than 45 work-related days this calendar year on which you do not return home?
help: Give your best estimate. Tell HR if this changes.
type: boolean
ask_when: source_tax_liable and residence_country_group == 'LI' and daily_return_liechtenstein == False
required_when: 'true'
depends_on: [residence_country_group, source_tax_liable, daily_return_liechtenstein]
used_by: [zh_source_tax, hr_employer]
sources: ['S1:centerOfLife__moreThanFortyFiveNonReturnDays', 'S1:leaf:216', 'S1:leaf:217']
decisions: [D-19, D-02]
open_questions: []
---

## What
Whether a Liechtenstein resident who does not return daily expects more than 45 work-related non-return days in the calendar year (yes / no). A forward-looking estimate for a new hire (D-19).

## When we ask
When the employee is liable, lives in Liechtenstein and does not return home every day.

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `residence_country_group`, `daily_return_liechtenstein`.

## Who needs it
- `zh_source_tax`: "Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr?" Yes → "Ja" (S1:leaf:217 "Tarif: A0N"), No → "Nein" (S1:leaf:216 "Grundsätzlich keine Quellensteuerpflicht") (S1:centerOfLife__moreThanFortyFiveNonReturnDays).
- `hr_employer`: re-run task when the estimate changes (D-19).
