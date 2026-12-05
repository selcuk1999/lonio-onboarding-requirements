---
id: first_working_day
kind: question
step: start
order: 10
label: What is your first working day?
help: 'Please confirm the date you agreed with HR. If HR has already entered a planned date, it is shown here: correct it if it has changed. Your pension insurance start is calculated from this date.'
type: date
format: DD.MM.YYYY
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [hr_employer, insurance_start_date]
sources: ['S3:T-24', 'S3:T-26', 'S3:T-28']
decisions: [D-11, D-17]
open_questions: [OQ-06]
---

## What
The employee's first working day, a single calendar date entered and shown as `DD.MM.YYYY`. The employee confirms it because it often moves (S3:T-24, S3:T-26).

## When we ask
Always. It is the first question of the form (D-17): HR calls it "the number one thing" (S3:T-24).

## When it is required
Always required; it can never be left empty, because the insurance start date is computed from it.

## Depends on
Nothing. If HR has a planned date when inviting the employee, the field is pre-filled with it and the employee confirms or corrects it; otherwise the employee enters it (D-11). The stored answer is always the date the employee confirmed.

## Who needs it
- `hr_employer`: HR needs the first working day (S3:T-24) — sent as `HR:first_working_day`.
- `insurance_start_date` (derived) for the pension fund: insurance starts on the 1st of the following month, or on that day if it is the 1st (S3:T-26, S3:T-28).

## Edge cases
- Julia moved her first working day to 15 March after HR had already registered her; the fund then had a wrong insurance start (S3:T-26). Changes after submission: see OQ-06 (interim: editable until that day, every change recomputes `insurance_start_date` and creates an HR task).
- A first working day on the 1st of a month keeps that day as the insurance start (S3:T-28).
