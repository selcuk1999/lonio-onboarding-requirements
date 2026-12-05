---
id: spouse_date_of_birth
kind: question
step: family
order: 20
label: Date of birth of your spouse or registered partner
type: date
format: DD.MM.YYYY
ask_when: civil_status in ('married', 'registered_partnership')
required_when: 'true'
depends_on: [civil_status]
used_by: [pension_fund, hr_employer]
sources: ['S2:P-05.spouse_s_date_of_birth', 'S2:P-07.spouse_s_date_of_birth', 'S2:P-04', 'S3:T-32', 'S3:T-34', 'S3:T-36']
decisions: [D-09, D-22]
open_questions: [OQ-03, OQ-05]
---

## What
Date of birth of the spouse or registered partner, `DD.MM.YYYY` (no 1st-of-month rule, S2:P-05.spouse_s_date_of_birth).

## When we ask
When the employee is married or in a registered partnership. For registered partners it is asked provisionally, so that nobody has to be chased later if the fund wants it (D-09). Not asked for single, separated, divorced or widowed (S3:T-32 ties it to married; OQ-05).

**Accepted exception (D-22):** for registered partners this is a known over-ask: the portal shows the field only for Married (S2:P-05.spouse_s_date_of_birth; S2:P-04 vs S2:P-05) and Anna does not know whether the fund wants the partner's details (S3:T-34, S3:T-36). The human confirmed it as an accepted exception until the fund answers the open question on registered partnerships (OQ-03). If the fund says it does not need it, narrow `ask_when` to `civil_status == 'married'` and remove `HR:partner_date_of_birth`.

## When it is required
Always required when asked (the portal blocks Married without it: "Spouse's date of birth is required.", S2:P-07.spouse_s_date_of_birth).

## Depends on
`civil_status`.

## Who needs it
- `pension_fund`: field "Spouse's date of birth", shown and required when Civil status = Married (S2:P-05.spouse_s_date_of_birth, S2:P-07.spouse_s_date_of_birth; S3:T-32). Mapped only for `married`.
- `hr_employer`: for registered partners, sent as `HR:partner_date_of_birth` together with the civil-status task, so HR can give it to the fund if asked (S3:T-36, OQ-03).
