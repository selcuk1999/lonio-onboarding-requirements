---
# One file per consumer: requirements/<process>/outputs/<id>.md
id: pension_fund                # pension_fund | zh_source_tax | hr_employer
consumer: pension_fund
source: S2                      # the source that describes this consumer's input
applies_when: "true"            # for whom this consumer needs data at all
mappings:
  - target: S2:P-01.first_name  # S1:<question>, S2:<field ref>, or HR:<name> for the employer
    value: "first_name"         # expression producing the exact value the consumer expects
    when: "true"                # optional: only map when true
    required: true              # value may not be empty when mapped
    sources: [S2:P-01.first_name]
  - target: S1:child-N__childGroup
    for_each: children          # list question: mapping evaluated once per entry (child-1, child-2, ...)
    value: "{'minor': 'Minderjährig'}[child_age_group]"
not_mapped:                     # calculator questions deliberately not mapped, with reason
  - target: S1:someQuestion
    reason: "..."
---

## Purpose
Who the consumer is, what they do with the data, how the data gets there (manual entry by HR today).

## Mapping notes
Anything a builder must know beyond the table (formats, value tables, timing, re-submission).
