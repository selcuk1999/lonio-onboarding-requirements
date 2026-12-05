---
id: last_name
kind: question
step: personal
order: 20
label: Last name
type: string
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [pension_fund, hr_employer]
sources: ['S2:P-01.last_name', 'S2:P-06.last_name', 'S3:T-13', 'S3:T-14', 'S3:T-16']
decisions: []
open_questions: []
---

## What
The employee's last name, free text.

## When we ask
Always.

## When it is required
Always required ("Last name is required.", S2:P-06.last_name).

## Depends on
Nothing.

## Who needs it
- `pension_fund`: field "Last name", required (S2:P-01.last_name, S2:P-06.last_name).
- `hr_employer`: name for posted documents (S3:T-13, S3:T-14, S3:T-16).
