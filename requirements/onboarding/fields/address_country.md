---
id: address_country
kind: question
step: address
order: 50
label: Country
help: Choose the country of your home address.
type: country
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [hr_employer, lives_in_switzerland, residence_country_group]
sources: ['S3:T-14', 'S3:T-48', 'S1:centerOfLife__residenceInSwitzerland', 'S1:centerOfLife__country']
decisions: [D-07]
open_questions: []
---

## What
Country of the home address, chosen from a country list and stored as an ISO 3166 alpha-2 code (`CH`, `DE`, `LI`, ...). Display the country name to the employee.

## When we ask
Always.

## When it is required
Always required (S3:T-14).

## Depends on
Nothing. Because the address is the main residence (D-07), the country also decides whether the employee lives in Switzerland (`lives_in_switzerland`) and which country group the calculator gets (`residence_country_group`).

## Who needs it
`hr_employer`: HR posts a lot of documents, so the address must be complete: "Street, number, postcode, town, country" (S3:T-14), "the way you would write it on an envelope" (S3:T-16).
- Through `lives_in_switzerland`: the source-tax rule "living abroad and working here" (S3:T-48, S3:T-49) and the calculator question "Hauptwohnsitz in der Schweiz?" (S1:centerOfLife__residenceInSwitzerland).
- Through `residence_country_group`: calculator question "Wohnsitzstaat" (S1:centerOfLife__country).

## Edge cases
Employees living across the border, e.g. Stefan in Konstanz (DE) and the warehouse employee in Liechtenstein (LI) (S3:T-48).
