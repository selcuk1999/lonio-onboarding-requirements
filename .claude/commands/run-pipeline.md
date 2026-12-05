---
description: Run the requirements pipeline end to end (stages 0-5) for a process (default onboarding)
argument-hint: "[process]"
---

Run the pipeline described in CLAUDE.md for process `$ARGUMENTS` (default `onboarding`).

1. **Ingest.** `make ingest`. Then run the `portal-transcriber` agent if any screenshot fingerprint in
   `sources/S2-pension-portal/snapshot.meta` changed or `screens.md` is missing.
2. **Extract.** Run one `claim-extractor` agent per source, in parallel (S1, S2, S3). Gate: `make check-claims`.
3. **Reconcile.** Run the `reconciler` agent. Gate: `make check-model`.
4. **Decide.** STOP and show the human: `work/02-model/conflicts.md`, `gaps.md`, `decisions-proposed.md`,
   each in two lines with the recommendation. Write the human's answers to `work/03-decisions/decisions.md`
   (`Status: decided`, with the date and "decided by"). Do not continue without the human.
5. **Generate.** Run the `requirements-writer` agent. Gate: `make lint checks`.
6. **Verify.** Run `evidence-auditor`, `cold-builder` and `privacy-reviewer` in parallel.
   Summarise the reports. Route findings: wording or format → writer; anything that changes what we
   ask, of whom, or when → human first. Rerun 5 and 6 (max 3 rounds).
7. Report: what changed in `requirements/` (git diff --stat), check results, remaining open questions.
