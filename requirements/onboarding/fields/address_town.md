---
id: address_town
kind: question
step: address
order: 40
label: Town
type: string
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [hr_employer]
sources: ['S3:T-14']
decisions: [D-07]
open_questions: []
---

## What
Town of the home address, free text.

## When we ask
Always.

## When it is required
Always required (S3:T-14).

## Depends on
Nothing.

## Who needs it
`hr_employer`: HR posts a lot of documents, so the address must be complete: "Street, number, postcode, town, country" (S3:T-14), "the way you would write it on an envelope" (S3:T-16).
