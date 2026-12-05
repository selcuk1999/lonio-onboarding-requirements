---
id: bring_permit_reminder
kind: notice
step: finish
order: 10
label: If you hold a Swiss residence or work permit, please bring it on your first working day.
ask_when: lives_in_switzerland == False or is_swiss == False
depends_on: [lives_in_switzerland, is_swiss]
used_by: [hr_employer]
sources: ['S3:T-42', 'S3:T-43']
decisions: [D-18, D-04, D-05]
open_questions: [OQ-08]
---

## What
A reminder shown on the final page (step `finish`, D-18), before the summary. No answer is collected. HR asked for it: "remind people to bring their permit. Half of them forget" (S3:T-42). Final wording is open (S3:T-43, OQ-08); the text above is the interim wording.

## When we ask
To everyone not known to be Swiss: people living abroad (their nationality is not asked, D-04) and people living in Switzerland who answered "No" to Swiss citizenship (D-18). Not shown to Swiss residents. The wording is conditional ("If you hold ...") because a Swiss person living abroad, like Stefan, also sees it.

## Depends on
`lives_in_switzerland`, `is_swiss`.

## Who needs it
`hr_employer`: HR asked for it, so that fewer people forget their permit on day one (S3:T-42). It produces no value in the `hr_employer` payload: the benefit for HR is the permit brought on the first working day, not data.
