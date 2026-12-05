---
id: date_of_birth
kind: question
step: personal
order: 30
label: Date of birth
type: date
format: DD.MM.YYYY
ask_when: 'true'
required_when: 'true'
depends_on: []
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
Nothing. No content check beyond a real calendar date: no source asks for one (the fund portal shows only "… is required." errors, S2:P-06.date_of_birth).

## Who needs it
`pension_fund`: field "Date of birth", required, `DD.MM.YYYY` (S2:P-01.date_of_birth, S2:P-03.date_of_birth). The calculator does not ask for age and HR did not ask for it.
