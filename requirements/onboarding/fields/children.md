---
id: children
kind: question
step: source_tax
order: 30
label: Your children who are minors, or of age and in their first education
help: 'Add each biological or adopted child of yours (and, if you are married or in a registered partnership, of your spouse or partner) who is a minor, or of age and still in their first education. Other children do not change your source tax: do not add them. If there are none, say so.'
type: list
item_fields: [child_group, child_in_same_household, child_custody_type, child_has_custody, child_shared_custody, child_common_household_other_parent, child_alternating_care, child_main_financial_contributor, child_mainly_supported]
ask_when: source_tax_liable
required_when: 'true'
depends_on: [source_tax_liable]
used_by: [zh_source_tax, has_children]
sources: ['S1:withChildren', 'S1:child-N__childGroup', 'S1:leaf:63', 'S1:leaf:31', 'S1:leaf:76', 'S1:leaf:47', 'S1:node:8', 'S1:node:9']
decisions: [D-14, D-16]
open_questions: [OQ-07, OQ-09]
---

## What
A list with one entry per qualifying child. For each entry the per-child questions listed in `item_fields` are asked. No name or date of birth of the child is collected: the calculator never asks for them.

## When we ask
Only when the employee is liable to source tax.

## When it is required
Required when asked. The calculator needs a "Ja" / "Nein" for withChildren (S1:withChildren), so the employee must
either add at least one child or state explicitly that there are no such children; an untouched list is not an
answer, an explicitly empty list is (then `has_children` is false). The control for the explicit "none" is a
builder default (`process.md`, Builder defaults).

## Depends on
`source_tax_liable`. Only children who are minors or of age in first education are collected (D-14): a child in
the calculator's third group "weder noch" gives the same result as no child. This is verified deterministically
over the whole crawl by `pipeline/checks/verify_d14.py`: 60 of 60 "weder noch" end states give the same result as
the twin end state without children, 0 differ. Examples: S1:leaf:63 (Tarif: A0Y) = S1:leaf:31 (A0Y, no child);
S1:leaf:76 (C0Y) = S1:leaf:47 (C0Y, no child). This is why the help text can tell the employee that other children
do not change their source tax.

## Who needs it
`zh_source_tax`: `has_children` → withChildren "Ja" / "Nein" (S1:withChildren; the calculator words it
"Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?" for the married group, S1:node:8,
and "Leibliche oder adoptierte Kinder der Person?" otherwise, S1:node:9; OQ-09), and one block `child-1`,
`child-2`, ... per entry, in list order (S1:child-N__childGroup). The tariff effect of two or more children was
not observed (OQ-07); HR runs the calculator (D-16).

## Edge cases
- Entry order = calculator order (child-1 is the first entry).
- Removing an entry removes its answers.
