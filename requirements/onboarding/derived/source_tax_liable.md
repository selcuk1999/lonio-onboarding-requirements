---
id: source_tax_liable
kind: derived
type: boolean
compute: None if lives_in_switzerland == None else ((not lives_in_switzerland) or (is_swiss == False and has_c_permit == False and not (spouse_lives_in_switzerland == True and (spouse_is_swiss == True or spouse_has_c_permit == True))))
depends_on: [lives_in_switzerland, is_swiss, has_c_permit, spouse_lives_in_switzerland, spouse_is_swiss, spouse_has_c_permit]
used_by: [zh_source_tax, hr_employer, church_member, spouse_has_income, children, daily_return_germany, daily_return_liechtenstein, daily_return_reasonable, non_return_days_over_45, proof_non_return_days_over_60, residence_certificate_provided]
sources: ['S3:T-08', 'S3:T-10', 'S3:T-38', 'S3:T-44', 'S3:T-48', 'S3:T-49']
decisions: [D-01, D-03, D-10]
open_questions: []
---

## What
Whether the employee must answer the source-tax (calculator) questions. True when the employee lives abroad, or is not Swiss, has no C permit and does not benefit from the spouse exception. Empty (`None`) while the home country is not answered. For a resident who has not yet answered the citizenship / permit / spouse questions it is `false` (an exception to the README convention that derived values are `None` while inputs are missing; it changes nothing in the end: the form can only be submitted once the required tax-status questions are answered, and then the value is final). Never asked.

## Depends on
`lives_in_switzerland`, `is_swiss`, `has_c_permit`, `spouse_lives_in_switzerland`, `spouse_is_swiss`, `spouse_has_c_permit`. The rule is the final state of the meeting after its corrections: non-Swiss (S3:T-10) → except C permit (S3:T-38) → except spouse Swiss or C permit living here (S3:T-44) → people living abroad always, whatever passport (S3:T-48, S3:T-49). People abroad are always liable; permit and spouse exceptions do not apply to them (D-01).

## Who needs it
- Gate of step `source_tax` and of the `zh_source_tax` output: only liable people answer the calculator questions, the Swiss are no longer annoyed by the questionnaire (S3:T-08; D-03).
- `hr_employer`: `HR:source_tax_liable` and `HR:source_tax_reason`.

Note: "liable" here means "must answer the calculator". For a Liechtenstein resident the calculator itself can still answer "Grundsätzlich keine Quellensteuerpflicht" (D-02).

## Edge cases
- Maria: not Swiss, C permit → not liable (S3:T-38).
- Tomás: not Swiss, B permit, Swiss wife, both in Winterthur → not liable (S3:T-44).
- Stefan: Swiss, lives in Konstanz → liable (S3:T-48).
