---
id: spouse_has_c_permit
kind: question
step: tax_status
order: 50
label: Does your spouse or registered partner have a C permit?
type: boolean
ask_when: spouse_lives_in_switzerland == True and spouse_is_swiss == False
required_when: 'true'
depends_on: [spouse_lives_in_switzerland, spouse_is_swiss]
used_by: [source_tax_liable, hr_employer]
sources: ['S3:T-44', 'S3:T-46']
decisions: [D-06, D-10]
open_questions: []
---

## What
Whether the spouse or registered partner holds a C permit (yes / no). "Their permit if they have one" (S3:T-46) is reduced to C yes / no because only the C permit matters (D-06).

## When we ask
When the spouse lives in Switzerland and is not Swiss. Tomás's wife is Swiss, so he is not asked this (S3:T-44).

## When it is required
Always required when asked.

## Depends on
`spouse_lives_in_switzerland`, `spouse_is_swiss`.

## Who needs it
`source_tax_liable`: "If you're married to someone Swiss, or to someone with a C permit, and that person lives here, then you don't do source tax either" (S3:T-44, Tomás). Anna needs the spouse's nationality, permit and whether they live here (S3:T-46); the rule only needs the three yes/no facts (D-06). Applied to registered partners too (D-10).
