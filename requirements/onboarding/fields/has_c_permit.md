---
id: has_c_permit
kind: question
step: tax_status
order: 20
label: Do you have a C permit?
type: boolean
ask_when: lives_in_switzerland and is_swiss == False
required_when: 'true'
depends_on: [lives_in_switzerland, is_swiss]
used_by: [source_tax_liable, spouse_lives_in_switzerland, hr_employer]
sources: ['S3:T-38', 'S3:T-39']
decisions: [D-05]
open_questions: []
---

## What
Whether a non-Swiss employee living in Switzerland holds a C permit (yes / no). The permit type is not collected otherwise: only the C permit changes the rule (D-05).

## When we ask
When the employee lives in Switzerland and is not Swiss.

## When it is required
Always required when asked.

## Depends on
`lives_in_switzerland`, `is_swiss`.

## Who needs it
`source_tax_liable`: people with a C permit "are treated like Swiss people" and do not do source tax (S3:T-38, Maria). Part of `HR:source_tax_reason`.
