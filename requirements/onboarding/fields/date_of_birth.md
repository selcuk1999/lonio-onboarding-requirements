---
id: date_of_birth
kind: question
step: personal
order: 30
label: Date of birth
type: date
format: DD.MM.YYYY
validation:
- {rule: value < first_working_day, message: Your date of birth must be before your first working day.}
ask_when: 'true'
required_when: 'true'
depends_on: [first_working_day]
used_by: [pension_fund]
sources: ['S2:P-01.date_of_birth', 'S2:P-03.date_of_birth', 'S2:P-06.date_of_birth']
decisions: []
open_questions: []
---

## What
The employee's date of birth, entered and shown as `DD.MM.YYYY`.

## When we ask
Always.

## When it is required
Always required ("Date of birth is required.", S2:P-06.date_of_birth).

## Depends on
`first_working_day` only for the plausibility check (the date of birth must be earlier).

## Who needs it
`pension_fund`: field "Date of birth", required, `DD.MM.YYYY` (S2:P-01.date_of_birth, S2:P-03.date_of_birth). The calculator does not ask for age and HR did not ask for it.
