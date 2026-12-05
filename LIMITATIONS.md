# Limits of the pipeline

Where it stands, where each problem comes from, and the direction I would take next.
Open questions **about the domain** (what the fund means by "canton", Liechtenstein, ...) are not
here; they are in [`requirements/onboarding/open-questions.md`](requirements/onboarding/open-questions.md),
each with an interim behaviour. This file is about the **machine**.

## 1. Correctness: what is proven, what is only reviewed

| Property | How it is ensured | Strength |
|---|---|---|
| Quotes are real | `check_claims.py`: verbatim match in the cited unit | proven |
| Nothing in a source is skipped | coverage of every turn, screenshot and calculator question | proven (at unit level) |
| Every claim reaches the model | `check_model.py` | proven |
| Format, references, dependencies are consistent | `lint.py` | proven |
| No registration gets blocked (we never ask too little) | calculator replay + fuzz on thousands of employees + "no empty required output value" | proven for the crawled calculator and the 7 fund fields |
| No question without a consumer | `lint.py` "minimal" check | proven (structurally) |
| The **interpretation** of a source is right | evidence-auditor (AI), human decisions | reviewed, **not proven** |
| A builder needs no questions | cold-builder (AI simulation) | reviewed, **not proven** |

**Main limitation: the deterministic gates prove consistency and completeness, not meaning.**
If the extractor misreads a sentence *and* quotes it correctly, every gate stays green.
- *Origin:* meaning lives in natural language; only a model (or a person) can read it.
- *Mitigation today:* claims are atomic and quoted, so a misreading is local and visible; an independent auditor
  re-reads the sources without seeing the pipeline's reasoning; people decide everything that is a judgement.
- *Direction:* (a) run the extractor twice with different models or prompts and diff the claims: disagreement
  is where reading is hard; (b) a small golden set of hand-verified claims per source, used as a regression test of
  the extractor prompt; (c) person-from-the-source scenarios are written **before** generation, by a different agent, so
  they test the requirements instead of mirroring them.

**Reviewers share blind spots with the writer.** All agents are the same model family.
- *Direction:* use a different model for the auditors; rotate review prompts; sample-check by a human.

**Some behaviour is specified in prose only, so no check covers it.** The D-21 "Update <consumer>" tasks
(compare old and new payloads) and the platform interface (D-20) cannot be expressed in the expression language.
- *Direction:* model payload diffs as a first-class check (`run_checks.py` could replay each scenario twice, before and
  after an edit, and assert the update tasks), and fix a JSON schema for the platform interface.

**The calculator mapping cites crawl node ids (`S1:node:<n>`) for wording variants that a human cannot see in the
Markdown sources.** They resolve in code, but a reviewer must trust the crawl.
- *Direction:* render the relevant nodes (question text as displayed at that node) into `questions.md`.

## 2. Source coverage

**Calculator: only one child was crawled.** The crawler does not press "Ein weiteres Kind erfassen", to avoid a
combinatorial explosion (1,912 states with one child). The replay checks every further child against the child-1 block,
so completeness holds, but the **effect** of several children on the result (tariff digit) was never observed.
- *Origin:* exhaustive crawl ≈ product of all options; children multiply it.
- *Direction:* a targeted second crawl with 2-3 children on a few parent paths; or read the decision logic
  from the app's JavaScript bundle and compare it with the crawl.

**Calculator: only radio buttons are supported.** A new control type (dropdown, number, date) would show up as
`__unsupported__` in the crawl but would not be explored.
- *Direction:* make the crawler fail loudly on unknown controls, and add handlers (sampled values for free inputs).

**Portal: 7 screenshots are all we know.** Validation rules (date format errors, enforcement of "1st of a month"),
what happens for Divorced / Widowed / registered partnership, and the meaning of "Canton" are not visible.
- *Origin:* static screenshots of an interactive system.
- *Direction:* a crawler on the real (test) portal like the one for the calculator; until then, open questions.

**Screenshot transcription is checked by the same agent (second pass), not independently.**
- *Direction:* two independent transcriptions + diff, or OCR as a cross-check for verbatim labels.

**Transcript ingest expects "Speaker: text" in a PDF.** Audio or another layout needs a new ingest step (speech to text,
speaker diarisation), after which everything downstream is unchanged.

## 3. Change over time

**Change detection is manual.** `snapshot.meta` and `make diff-sources` show what changed, but nobody is told.
- *Direction:* a scheduled job that re-fetches the calculator page, compares the bundle hash (cheap), and re-crawls and
  opens a change note when it differs: the start of `/source-changed`.

**Claim ids are not guaranteed stable across reruns.** Extraction is an LLM step; a rerun may renumber claims,
which makes diffs noisy.
- *Direction:* deterministic ids (hash of evidence ref + normalised statement), or an extractor mode that receives
  the previous claims and must keep ids for unchanged facts (already asked for in `/source-changed`, not enforced).

**Incremental rerun is orchestrated by a prompt (`/source-changed`), not by code.**
- *Direction:* a small Claude Agent SDK runner with a fixed stage graph, caching each stage by the hash of its inputs
  (like `make`), so only stages whose inputs changed rerun, and the gates are enforced by code, not by instruction.

## 4. Scope of the result

- **Labels are English only.** A Swiss product needs DE/FR/IT; label keys would be the next format extension.
- **We hand over calculator answers, not the tariff code** (D-16). Computing it from the crawled tree is possible
  (the replay already reaches the end state), but it is a product decision with legal weight, so not done silently.
- **The "AI builds and tests" step is only partly real.** `prototype/index.html` is generated mechanically from the
  requirements and the 27 scenarios pass inside it in a browser (`make prototype`), but it is a compiler output, not an
  independent build: it proves the requirements are executable, not that an engineer reading the prose would build the
  same thing (the cold-builder review covers that, by simulation). The next step is an agent building the real form from
  the Markdown alone and the same scenarios running against that UI.

## 5. Human step

- The decision step is the bottleneck by design. 7 of 22 decisions were taken one by one; 15 were accepted as a reviewed
  list (recorded as such in `decisions.md`). Batch acceptance is efficient but weaker.
- *Direction:* rank decisions by impact (how many people and requirements they affect, from `Affects`), and only ask
  the high-impact ones individually.

## 6. Cost and time

One full run: about 45 minutes of agent time and roughly 1.3 M tokens; the calculator crawl takes about 6 minutes.
A source change should not rerun everything; see §3.
