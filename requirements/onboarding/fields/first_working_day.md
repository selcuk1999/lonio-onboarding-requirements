---
id: first_working_day
kind: question
step: start
order: 10
label: What is your first working day?
help: 'Please confirm the date you agreed with HR. If HR has already entered a planned date, it is shown here: correct it if it has changed. Your pension insurance start is calculated from this date. If it changes later, you can update it here until the day before you start.'
type: date
format: DD.MM.YYYY
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [hr_employer, insurance_start_date]
sources: ['S3:T-24', 'S3:T-26', 'S3:T-28']
decisions: [D-11, D-17, D-20, D-21]
open_questions: [OQ-06]
---

## What
The employee's first working day, a single calendar date entered and shown as `DD.MM.YYYY`. The employee confirms it because it often moves (S3:T-24, S3:T-26).

## When we ask
Always. It is the first question of the form (D-17): HR calls it "the number one thing" (S3:T-24).

## When it is required
Always required; it can never be left empty, because the insurance start date is computed from it.

## Depends on
No other answer. Pre-fill: the planned first working day is an optional input from HR through the platform (D-20; `process.md`, "Interface with the Lonio platform"). If HR gave one, the field is pre-filled with it and the employee confirms or corrects it; otherwise the employee enters it (D-11). The stored answer, and every payload, always holds the date the employee confirmed.

## Who needs it
- `hr_employer`: HR needs the first working day (S3:T-24) — sent as `HR:first_working_day`.
- `insurance_start_date` (derived) for the pension fund: insurance starts on the 1st of the following month, or on that day if it is the 1st (S3:T-26, S3:T-28).

## Edge cases
- Julia moved her first working day to 15 March after HR had already registered her; the fund then had a wrong insurance start (S3:T-26). Changes after submission (D-21): the employee can change it (like any answer) until the day before the first working day; `insurance_start_date` is recomputed, and every changed payload value creates an HR task "Update <consumer>" with old → new (here `HR:first_working_day` and, if the insurance start moves, `S2:P-01.insurance_start_date`). See `process.md`, "Changes after submission". From the first working day on: OQ-06.
- A first working day on the 1st of a month keeps that day as the insurance start (S3:T-28).
