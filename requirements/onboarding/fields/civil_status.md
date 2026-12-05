---
id: civil_status
kind: question
step: family
order: 10
label: What is your civil status?
help: 'The pension fund needs your civil status to register you. If you pay tax at source, it also affects your tax tariff. Registered partnership and separated are listed on their own so that they are passed on correctly.'
type: enum
options:
- {value: single, label: Single}
- {value: married, label: Married}
- {value: registered_partnership, label: In a registered partnership}
- {value: separated, label: Separated}
- {value: divorced, label: Divorced}
- {value: widowed, label: Widowed}
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [pension_civil_status, tax_civil_status, spouse_date_of_birth, spouse_lives_in_switzerland, spouse_has_income, hr_employer, pension_fund]
sources: ['S2:P-03.civil_status', 'S2:P-06.civil_status', 'S1:civilStatus', 'S3:T-32', 'S3:T-34', 'S3:T-36']
decisions: [D-08]
open_questions: [OQ-03, OQ-04]
---

## What
The employee's civil status, one of six values: single, married, registered partnership, separated, divorced, widowed (D-08). It is the smallest list that maps correctly to both the pension fund and the calculator.

## When we ask
Always.

## When it is required
Always required (the portal requires it: "Civil status is required.", S2:P-06.civil_status).

## Depends on
Nothing.

## Who needs it
- `pension_fund` through `pension_civil_status`: Single / Married / Divorced / Widowed (S2:P-03.civil_status). Registered partnership and separated have no portal option (OQ-03, OQ-04).
- `zh_source_tax` through `tax_civil_status`: "Verheiratet oder eingetragene Partnerschaft" or "Ledig, Geschieden, Getrennt, Verwitwet" (S1:civilStatus).
- Decides whether the spouse's date of birth (S3:T-32) and the spouse questions of the source-tax rule (S3:T-44) are asked.
- `hr_employer`: task when the fund has no matching option.

## Edge cases
- Why the help text: the privacy review noted that "In a registered partnership" can reveal sensitive personal information. It is needed (no portal option → HR task, OQ-03; calculator groups it with married, S1:civilStatus), so the help text says why it is asked, in the consumers' terms (S2:P-03.civil_status, S1:civilStatus).
- Daniel (finance) is in a registered partnership (S3:T-34); nobody knows what the fund's screen does for him (S3:T-36) → OQ-03.
