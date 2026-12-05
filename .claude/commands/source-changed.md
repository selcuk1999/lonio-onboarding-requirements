---
description: Incremental rerun after a source changed (S1 calculator, S2 portal, S3 meeting, or a new source)
argument-hint: "<S1|S2|S3|new:<name>>"
---

A source changed: `$ARGUMENTS`. Keep the requirements correct with the smallest rerun that is still safe.

1. **Re-ingest only that source** (`make crawl`, `portal-transcriber`, or `transcript_to_turns.py`;
   for a new source, write its ingest step first so it gets citable refs `S4:...` and a `snapshot.meta`).
2. **See what changed.** `make diff-sources`. For the calculator, compare `questions.md` and `outcomes.md`.
   Write a short change note: questions or options added/removed, conditions changed, results changed.
3. **Re-extract only that source** with `claim-extractor`. Keep existing claim ids for unchanged facts.
   Gate: `make check-claims`. Then diff `work/01-claims/<S>.yaml` against git: added / removed / changed claims.
4. **Impact.** Find every requirement that cites a changed or removed ref or claim:
   `grep -rl "<ref>" requirements/`. Also follow `depends_on` and `used_by` from those items: the impact set.
5. **Reconcile.** Rerun `reconciler`: it sees new conflicts and gaps across sources. Gate: `make check-model`.
6. **Human.** Show only the new or changed conflicts, gaps and decisions. Get decisions.
7. **Regenerate** with `requirements-writer`, limited to the impact set plus new items. Gate: `make lint checks`.
   A removed calculator question shows up in lint (mapped target no longer exists); a new question
   shows up in lint (neither mapped nor not_mapped) and in the replay (calculator asks something we do not answer).
8. **Verify.** Run all three reviewers on the whole package (not only the impact set: a change can break
   something far away). Then `git diff requirements/` is the change for engineering, with its evidence trail.
