---
id: spouse_is_swiss
kind: question
step: tax_status
order: 40
label: Does your spouse or registered partner have Swiss citizenship?
type: boolean
ask_when: spouse_lives_in_switzerland == True
required_when: 'true'
depends_on: [spouse_lives_in_switzerland]
used_by: [source_tax_liable, spouse_has_c_permit, hr_employer]
sources: ['S3:T-44', 'S3:T-46']
decisions: [D-06, D-10]
open_questions: []
---

## What
Whether the spouse or registered partner is a Swiss citizen (yes / no). The spouse's nationality itself is not collected (D-06).

## When we ask
When `spouse_lives_in_switzerland` was answered "Yes" (which already implies the employee lives here, is not Swiss, has no C permit and is married or partnered).

## When it is required
Always required when asked.

## Depends on
`spouse_lives_in_switzerland`.

## Who needs it
`source_tax_liable`: "If you're married to someone Swiss, or to someone with a C permit, and that person lives here, then you don't do source tax either" (S3:T-44, Tomás). Anna needs the spouse's nationality, permit and whether they live here (S3:T-46); the rule only needs the three yes/no facts (D-06). Applied to registered partners too (D-10).
