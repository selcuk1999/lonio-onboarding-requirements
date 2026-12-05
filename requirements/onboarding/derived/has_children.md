---
id: has_children
kind: derived
type: boolean
compute: len(children) > 0
depends_on: [children]
used_by: [zh_source_tax]
sources: ['S1:withChildren']
decisions: [D-14]
open_questions: []
---

## What
True when at least one qualifying child was added to `children`. Never asked separately: the list itself says whether there are children.

## Depends on
`children`.

## Who needs it
`zh_source_tax`: "Leibliche oder adoptierte Kinder der Person (oder der Ehegatten bzw. Partner)?" True → "Ja", False → "Nein" (S1:withChildren).
