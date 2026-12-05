---
id: has_children
kind: derived
type: boolean
compute: None if children == None else len(children) > 0
depends_on: [children]
used_by: [zh_source_tax]
sources: ['S1:withChildren', 'S1:node:8', 'S1:node:9']
decisions: [D-14]
open_questions: [OQ-09]
---

## What
True when at least one qualifying child was added to `children`, false when the employee stated that there are none (empty list). Empty (`None`) while `children` is not asked or not answered. Never asked separately: the list itself says whether there are children.

## Depends on
`children`.

## Who needs it
`zh_source_tax`: question withChildren, True → "Ja", False → "Nein" (S1:withChildren). The calculator words it "Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?" after civilStatus = "Verheiratet oder eingetragene Partnerschaft" (S1:node:8) and "Leibliche oder adoptierte Kinder der Person?" after "Ledig, Geschieden, Getrennt, Verwitwet" (S1:node:9); see `outputs/zh_source_tax.md` and OQ-09.
