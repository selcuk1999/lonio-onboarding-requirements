---
id: first_name
kind: question
step: personal
order: 10
label: First name
type: string
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [pension_fund, hr_employer]
sources: ['S2:P-01.first_name', 'S2:P-06.first_name', 'S3:T-13', 'S3:T-14', 'S3:T-16']
decisions: []
open_questions: []
---

## What
The employee's first name, free text, as it should appear on post and on the pension registration.

## When we ask
Always.

## When it is required
Always required (the portal rejects an empty first name: "First name is required.", S2:P-06.first_name).

## Depends on
Nothing.

## Who needs it
- `pension_fund`: field "First name", required (S2:P-01.first_name, S2:P-06.first_name).
- `hr_employer`: name for addressing posted documents (S3:T-13, S3:T-14, S3:T-16).
