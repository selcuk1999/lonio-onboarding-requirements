---
id: is_swiss
kind: question
step: tax_status
order: 10
label: Do you have Swiss citizenship?
type: boolean
ask_when: lives_in_switzerland
required_when: 'true'
depends_on: [lives_in_switzerland]
used_by: [source_tax_liable, has_c_permit, bring_permit_reminder, hr_employer, spouse_lives_in_switzerland]
sources: ['S3:T-08', 'S3:T-10', 'S3:T-48']
decisions: [D-04, D-01]
open_questions: []
---

## What
Whether the employee is a Swiss citizen (yes / no). The nationality itself is not collected: no consumer needs it (D-04).

## When we ask
Only when the employee lives in Switzerland. For people living abroad "it doesn't matter what passport you have" (S3:T-48; D-01, D-04).

## When it is required
Always required when asked.

## Depends on
`lives_in_switzerland`.

## Who needs it
`source_tax_liable`: "If you don't have a Swiss passport, you do source tax" (S3:T-10). Also decides who sees the permit reminder (D-18) and is part of `HR:source_tax_reason`.
