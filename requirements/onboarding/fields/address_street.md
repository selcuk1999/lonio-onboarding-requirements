---
id: address_street
kind: question
step: address
order: 10
label: Street
help: 'Your home address: the place where you mainly live. We also use it to post documents to you.'
type: string
ask_when: 'true'
required_when: 'true'
depends_on: []
used_by: [hr_employer]
sources: ['S3:T-14', 'S3:T-16']
decisions: [D-07]
open_questions: []
---

## What
Street name of the employee's home address (main residence). One address is collected and used both for post and to decide where the employee lives (D-07).

## When we ask
Always.

## When it is required
Always required: the address "has to be complete" (S3:T-14).

## Depends on
Nothing.

## Who needs it
`hr_employer`: HR posts a lot of documents, so the address must be complete: "Street, number, postcode, town, country" (S3:T-14), "the way you would write it on an envelope" (S3:T-16).
