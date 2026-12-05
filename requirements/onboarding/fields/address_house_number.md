---
id: address_house_number
kind: question
step: address
order: 20
label: House number
help: For example 12 or 12a. If your address has no house number, enter a dash (-).
type: string
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [hr_employer]
sources: ['S3:T-14']
decisions: [D-07]
open_questions: [OQ-12]
---

## What
House number of the home address, free text (numbers such as "12a" are allowed).

## When we ask
Always.

## When it is required
Always required (S3:T-14: "Street, number, ..."). Interim for addresses without a number: the employee enters "-" (OQ-12).

## Depends on
Nothing.

## Who needs it
`hr_employer`: HR posts a lot of documents, so the address must be complete: "Street, number, postcode, town, country" (S3:T-14), "the way you would write it on an envelope" (S3:T-16).
