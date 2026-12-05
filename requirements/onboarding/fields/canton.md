---
id: canton
kind: question
step: address
order: 60
label: In which canton do you live?
type: enum
options:
- {value: Aargau, label: Aargau}
- {value: Appenzell Ausserrhoden, label: Appenzell Ausserrhoden}
- {value: Appenzell Innerrhoden, label: Appenzell Innerrhoden}
- {value: Basel-Landschaft, label: Basel-Landschaft}
- {value: Basel-Stadt, label: Basel-Stadt}
- {value: Bern, label: Bern}
- {value: Fribourg, label: Fribourg}
- {value: Geneva, label: Geneva}
- {value: Glarus, label: Glarus}
- {value: Graubünden, label: Graubünden}
- {value: Jura, label: Jura}
- {value: Lucerne, label: Lucerne}
- {value: Neuchâtel, label: Neuchâtel}
- {value: Nidwalden, label: Nidwalden}
- {value: Obwalden, label: Obwalden}
- {value: Schaffhausen, label: Schaffhausen}
- {value: Schwyz, label: Schwyz}
- {value: Solothurn, label: Solothurn}
- {value: St. Gallen, label: St. Gallen}
- {value: Thurgau, label: Thurgau}
- {value: Ticino, label: Ticino}
- {value: Uri, label: Uri}
- {value: Valais, label: Valais}
- {value: Vaud, label: Vaud}
- {value: Zug, label: Zug}
- {value: Zurich, label: Zurich}
ask_when: lives_in_switzerland
required_when: 'true'
depends_on: [lives_in_switzerland]
used_by: [pension_fund]
sources: ['S2:P-01.canton', 'S2:P-02.canton', 'S2:P-06.canton', 'S2:P-04.canton', 'S2:P-05.canton']
decisions: [D-15]
open_questions: [OQ-01, OQ-02]
---

## What
Canton of the home address, chosen from exactly the 26 options of the pension portal, in portal order and spelling (S2:P-02.canton). The option value is the portal label itself.

## When we ask
Only when the home address is in Switzerland (D-15). People living abroad are not asked (there is no valid option for them, OQ-01).

## When it is required
Always required when asked (the portal rejects an empty canton: "Canton is required.", S2:P-06.canton).

## Depends on
`lives_in_switzerland`. Not derived from the postcode: no source contains a postcode → canton table (D-15).

## Who needs it
`pension_fund`: field "Canton" in section "Employee", required (S2:P-01.canton). Examples: Lena Keller = Zurich (S2:P-04.canton), Marco Rossi = Bern (S2:P-05.canton). Treated as the canton of residence until the fund confirms its meaning (D-15, OQ-02). Source tax does not need it: Zurich is used for everybody (S3:T-12, X-04).

## Edge cases
- Employee living abroad: not asked; the pension output leaves Canton out and HR gets the task `HR:task_pension_canton` (OQ-01).
- If the fund answers that it means the workplace canton, this question is removed and HR fills the canton (D-15).
