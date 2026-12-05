---
id: address_postcode
kind: question
step: address
order: 30
label: Postcode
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
Postcode of the home address, free text (foreign postcodes have other formats, so no format check).

## When we ask
Always.

## When it is required
Always required (S3:T-14).

## Depends on
Nothing.

## Who needs it
`hr_employer`: HR posts a lot of documents, so the address must be complete: "Street, number, postcode, town, country" (S3:T-14), "the way you would write it on an envelope" (S3:T-16).
