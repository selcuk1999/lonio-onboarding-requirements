---
id: insurance_start_date
kind: derived
type: date
format: DD.MM.YYYY
compute: first_working_day if day(first_working_day) == 1 else first_day_of_next_month(first_working_day)
depends_on: [first_working_day]
used_by: [pension_fund]
sources: ['S3:T-26', 'S3:T-28', 'S2:P-01.insurance_start_date', 'S2:P-06.insurance_start_date']
decisions: [D-11, D-21]
open_questions: []
---

## What
The pension insurance start date: the first working day if it is the 1st of a month, otherwise the 1st of the following month (S3:T-26, corrected by S3:T-28). Never asked.

## Depends on
`first_working_day` only. The rule always produces the 1st of a month, which is what the portal requires ("DD.MM.YYYY. Must be the 1st of a month.", S2:P-01.insurance_start_date).

## Who needs it
`pension_fund`: field "Insurance start date", always required, format `DD.MM.YYYY` (S2:P-01.insurance_start_date, S2:P-06.insurance_start_date).

## Edge cases
- 15.03.2026 → 01.04.2026 (Julia, S3:T-26).
- 01.06.2026 → 01.06.2026 (S3:T-28).
- 31.12.2026 → 01.01.2027 (year roll-over).
- Recomputed whenever `first_working_day` changes, also after submission (D-21); if the value changes, HR gets the task "Update <pension fund registration>" with `S2:P-01.insurance_start_date: <old> → <new>` (`process.md`, "Changes after submission").
