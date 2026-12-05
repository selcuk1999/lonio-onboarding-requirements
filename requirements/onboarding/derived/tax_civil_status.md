---
id: tax_civil_status
kind: derived
type: enum
options:
- {value: Verheiratet oder eingetragene Partnerschaft, label: Verheiratet oder eingetragene Partnerschaft}
- {value: 'Ledig, Geschieden, Getrennt, Verwitwet', label: 'Ledig, Geschieden, Getrennt, Verwitwet'}
compute: None if civil_status == None else ('Verheiratet oder eingetragene Partnerschaft' if civil_status in ('married', 'registered_partnership') else 'Ledig, Geschieden, Getrennt, Verwitwet')
depends_on: [civil_status]
used_by: [zh_source_tax, child_has_custody, child_shared_custody, child_main_financial_contributor]
sources: ['S1:civilStatus', 'S1:child-N__parentalCare', 'S1:child-N__custody', 'S1:child-N__mainFinancialContributor']
decisions: [D-08, D-10]
open_questions: []
---

## What
The civil status as the calculator groups it: "Verheiratet oder eingetragene Partnerschaft" for married and registered partnership, "Ledig, Geschieden, Getrennt, Verwitwet" for everyone else (S1:civilStatus); empty while the civil status is not answered. Never asked.

## Depends on
`civil_status`.

## Who needs it
- `zh_source_tax`: "Zivilstand" (S1:civilStatus).
- Per-child questions that the calculator shows only for one group: `child_has_custody` (single group, S1:child-N__parentalCare), `child_shared_custody` (married group, S1:child-N__custody), `child_main_financial_contributor` (S1:child-N__mainFinancialContributor).
