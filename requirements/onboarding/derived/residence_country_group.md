---
id: residence_country_group
kind: derived
type: enum
options:
- {value: DE, label: Deutschland}
- {value: LI, label: Liechtenstein}
- {value: other, label: Anderes Land}
compute: None if address_country in (None, 'CH') else ('DE' if address_country == 'DE' else ('LI' if address_country == 'LI' else 'other'))
depends_on: [address_country]
used_by: [zh_source_tax, daily_return_germany, daily_return_liechtenstein, residence_certificate_provided, hr_employer, daily_return_reasonable, non_return_days_over_45, proof_non_return_days_over_60]
sources: ['S1:centerOfLife__country', 'S1:leaf:66', 'S1:leaf:71']
decisions: [D-07]
open_questions: []
---

## What
For people living abroad: `DE` (Germany), `LI` (Liechtenstein) or `other` (any other country). Empty (`None`) for people living in Switzerland and while the country is not answered yet. Never asked.

## Depends on
`address_country`. The calculator only distinguishes Deutschland, Liechtenstein and Anderes Land (S1:centerOfLife__country), so no extra question is needed.

## Who needs it
- `zh_source_tax`: "Wohnsitzstaat" (S1:centerOfLife__country).
- Decides which cross-border questions are asked: Germany → `daily_return_germany` ...; Liechtenstein → `daily_return_liechtenstein` ...; `other` → none: an "Anderes Land" resident gets no further calculator question (S1:leaf:66, S1:leaf:71).
- `hr_employer`: Liechtenstein note (D-02).
