---
id: children
kind: question
step: source_tax
order: 30
label: Your children who are minors, or of age and in their first education
help: 'Add each biological or adopted child of yours (and, if you are married or in a registered partnership, of your spouse or partner) who is a minor, or of age and still in their first education. Other children do not change your source tax: do not add them. If there are none, tick "I have no such children".'
type: list
item_fields: [child_group, child_in_same_household, child_custody_type, child_has_custody, child_shared_custody, child_common_household_other_parent, child_alternating_care, child_main_financial_contributor, child_mainly_supported]
ask_when: source_tax_liable
required_when: 'true'
depends_on: [source_tax_liable]
used_by: [zh_source_tax, has_children]
sources: ['S1:withChildren', 'S1:child-N__childGroup', 'S1:leaf:63']
decisions: [D-14, D-16]
open_questions: [OQ-07, OQ-09]
---

## What
A list with one entry per qualifying child. For each entry the per-child questions listed in `item_fields` are asked. No name or date of birth of the child is collected: the calculator never asks for them.

## When we ask
Only when the employee is liable to source tax.

## When it is required
Required when asked: the employee must either add at least one child or tick "I have no such children" (an empty list then means: no qualifying children). The form cannot be submitted while the list is untouched.

## Depends on
`source_tax_liable`. Only children who are minors or of age in first education are collected: a child in the calculator's third group "weder noch" gives exactly the same result as no child (S1:leaf:63; D-14).

## Who needs it
`zh_source_tax`: `has_children` → "Leibliche oder adoptierte Kinder ...?" (S1:withChildren) and one block `child-1`, `child-2`, ... per entry, in list order (S1:child-N__childGroup). The tariff effect of two or more children was not observed (OQ-07); HR runs the calculator (D-16).

## Edge cases
- Entry order = calculator order (child-1 is the first entry).
- Removing an entry removes its answers.
