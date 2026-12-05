---
id: pension_civil_status
kind: derived
type: enum
options:
- {value: Single, label: Single}
- {value: Married, label: Married}
- {value: Divorced, label: Divorced}
- {value: Widowed, label: Widowed}
compute: '{''single'': ''Single'', ''married'': ''Married'', ''divorced'': ''Divorced'', ''widowed'': ''Widowed'', ''registered_partnership'': None, ''separated'': None}[civil_status]'
depends_on: [civil_status]
used_by: [pension_fund]
sources: ['S2:P-03.civil_status', 'S2:P-04.civil_status', 'S2:P-05.civil_status']
decisions: [D-08]
open_questions: [OQ-03, OQ-04]
---

## What
The civil status in the pension portal's wording. Empty (`None`) for registered partnership and separated, which have no portal option.

## Depends on
`civil_status` (lookup table in `compute`).

## Who needs it
`pension_fund`: field "Civil status", options exactly Single, Married, Divorced, Widowed (S2:P-03.civil_status). When empty, the field is not mapped and HR gets the task `HR:task_pension_civil_status` (OQ-03, OQ-04). We never guess "Married".
