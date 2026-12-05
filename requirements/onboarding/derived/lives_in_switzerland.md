---
id: lives_in_switzerland
kind: derived
type: boolean
compute: None if address_country == None else address_country == 'CH'
depends_on: [address_country]
used_by: [zh_source_tax, hr_employer, pension_fund, source_tax_liable, is_swiss, canton, bring_permit_reminder, has_c_permit, spouse_lives_in_switzerland]
sources: ['S3:T-48', 'S3:T-49', 'S1:centerOfLife__residenceInSwitzerland']
decisions: [D-07, D-01]
open_questions: []
---

## What
True when the home address (main residence) is in Switzerland, false when it is abroad, empty (`None`) while the country is not answered yet. Never asked.

## Depends on
`address_country` (D-07: one home address, residence derived from its country).

## Who needs it
- `source_tax_liable`: people living abroad and working here always do source tax (S3:T-48, S3:T-49; D-01).
- `zh_source_tax`: "Hauptwohnsitz in der Schweiz?" = "Ja" / "Nein" (S1:centerOfLife__residenceInSwitzerland).
- Decides whether `is_swiss`, `canton` and the whole step `tax_status` are shown; `pension_fund` maps the canton only when true; `hr_employer` gets a canton task when false.
