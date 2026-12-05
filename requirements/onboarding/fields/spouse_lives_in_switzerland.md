---
id: spouse_lives_in_switzerland
kind: question
step: tax_status
order: 30
label: Does your spouse or registered partner live in Switzerland?
type: boolean
ask_when: lives_in_switzerland and is_swiss == False and has_c_permit == False and civil_status in ('married', 'registered_partnership')
required_when: 'true'
depends_on: [lives_in_switzerland, civil_status, is_swiss, has_c_permit]
used_by: [source_tax_liable, spouse_is_swiss, hr_employer, spouse_has_c_permit]
sources: ['S3:T-44', 'S3:T-46']
decisions: [D-06, D-10]
open_questions: []
---

## What
Whether the spouse or registered partner lives in Switzerland (yes / no).

## When we ask
When the employee lives in Switzerland, is not Swiss, has no C permit and is married or in a registered partnership. Asked first among the spouse questions: if "No", the exception cannot apply and nothing more is asked about the spouse (D-06).

## When it is required
Always required when asked.

## Depends on
`lives_in_switzerland`, `is_swiss`, `has_c_permit`, `civil_status`.

## Who needs it
`source_tax_liable`: "If you're married to someone Swiss, or to someone with a C permit, and that person lives here, then you don't do source tax either" (S3:T-44, Tomás). Anna needs the spouse's nationality, permit and whether they live here (S3:T-46); the rule only needs the three yes/no facts (D-06). Applied to registered partners too (D-10).
