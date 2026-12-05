---
id: daily_return_liechtenstein
kind: question
step: source_tax
order: 50
label: Do you return to your home in Liechtenstein every day after work?
type: boolean
ask_when: source_tax_liable and residence_country_group == 'LI'
required_when: 'true'
depends_on: [residence_country_group, source_tax_liable]
used_by: [zh_source_tax, non_return_days_over_45]
sources: ['S1:centerOfLife__dailyReturnToLiechtenstein', 'S1:leaf:125', 'S3:T-48']
decisions: [D-02]
open_questions: [OQ-11]
---

## What
Whether an employee living in Liechtenstein returns home every day (yes / no).

## When we ask
When the employee is liable to source tax and lives in Liechtenstein (S1:centerOfLife__dailyReturnToLiechtenstein).

## When it is required
Always required when asked.

## Depends on
`source_tax_liable`, `residence_country_group`.

## Who needs it
`zh_source_tax`: "Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein?" Yes → "Ja", No → "Nein" (S1:centerOfLife__dailyReturnToLiechtenstein). "Ja" leads to "Grundsätzlich keine Quellensteuerpflicht" (S1:leaf:125), which HR receives as the result (D-02, OQ-11).

## Edge cases
The warehouse employee living in Liechtenstein (S3:T-48).
