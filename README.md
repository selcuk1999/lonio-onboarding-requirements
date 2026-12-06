# Onboarding requirements pipeline

A pipeline of AI agents and deterministic checks that turns raw sources (a live calculator,
portal screenshots, a meeting transcript) into requirements that an engineering agent can
build from **without asking a single question**. Every line carries proof.

**Live, in the browser (no install):**
- ▶ **[Clickable prototype](https://selcuk1999.github.io/lonio-onboarding-requirements/prototype/)**: the onboarding form **generated from the requirements**. Load a person
  from the sources, change answers, and watch which questions appear and what the pension fund, the Zurich calculator
  (live tariff from the crawl) and HR would receive. "Run all 27 scenarios" checks every test person in the page.
- ▶ **[How the pipeline works](https://selcuk1999.github.io/lonio-onboarding-requirements/docs/pipeline-flow.html)**: the pipeline as a diagram, each person's route through
  the form (click a person), and a map of every question with when it is asked and who needs it (click a question).

**In this repository:**
- **The result:** [`requirements/onboarding/`](requirements/onboarding/README.md). Start there.
- **Pictures on GitHub:** [`docs/PIPELINE.md`](docs/PIPELINE.md): diagrams, the question table, key design decisions.
- **Sources of the two pages:** [`prototype/index.html`](prototype/index.html) and [`docs/pipeline-flow.html`](docs/pipeline-flow.html),
  generated from the requirements (`make prototype` also checks 27/27 in a browser; `make flow`).
- **Its limits:** [`LIMITATIONS.md`](LIMITATIONS.md)
- **Walkthrough (video script):** [`docs/video-script.md`](docs/video-script.md): the pipeline, and what happens when a source changes.
- **How to run it:** [`CLAUDE.md`](CLAUDE.md), `/run-pipeline`, `/source-changed`, `Makefile`

## Results at a glance

| | |
|---|---|
| Sources | S1 live Zürich calculator (crawled: 1,912 states, 1,010 end states, 22 questions) · S2 7 portal screenshots · S3 55-turn meeting |
| Claims | 197 (S1 128 · S2 27 · S3 42), every quote verified verbatim, 100% source coverage |
| Requirements | 7 steps · 35 questions (9 per child) · 8 derived values · 1 notice · 3 consumer mappings |
| Decisions / open / out of scope | 22 decided by a human · 13 open questions, each with an interim behaviour · 6 exclusions |
| Executable checks | lint 0 errors · 27/27 persona scenarios · 3,000 random employees, 0 blocked registrations · mutation test 10/10 |
| Independent review (round 2) | evidence: 0 unsupported, 0 lost · cold-build: 0 blocking questions · privacy: 0 over-asked |

History of the review rounds, and how the pipeline's own checks got stronger: [`reports/README.md`](reports/README.md).

---

## The idea in one picture

Blue = code (no judgement) · violet = AI agent · orange = human · ✓ = gate that must pass before the next stage.
**More pictures** (how a person goes through the form, every question with when it is asked and who needs it, how the
test persons check it, what happens when a source changes, key design decisions): [`docs/PIPELINE.md`](docs/PIPELINE.md).

```mermaid
flowchart TB
  S1["<b>S1</b> Zurich source-tax calculator<br/>live website"]:::src
  S2["<b>S2</b> Pension fund portal<br/>7 screenshots"]:::src
  S3["<b>S3</b> HR meeting<br/>PDF transcript"]:::src
  S1 & S2 & S3 --> P0
  P0["<b>0 · Ingest</b> · code + vision agent<br/>crawl every calculator state, number the meeting turns,<br/>transcribe the screenshots verbatim"]:::code
  P0 -->|writes| O0[/"<b>sources/S1–S3</b>: every unit has an id<br/>✓ snapshot.meta fingerprints"/]:::art
  O0 -->|read by| P1["<b>1 · Extract</b> · 3 AI agents, one per source<br/>atomic claims with a verbatim quote and who needs it"]:::ai
  P1 -->|writes| O1[/"<b>work/01-claims</b>: 197 claims<br/>✓ check_claims.py: quotes verbatim, 100% of units covered"/]:::art
  O1 -->|read by| P2["<b>2 · Reconcile</b> · 1 AI agent<br/>one 'ask once' data model, conflicts, gaps, proposals"]:::ai
  P2 -->|writes| O2[/"<b>work/02-model</b><br/>✓ check_model.py: 197 / 197 claims accounted for"/]:::art
  O2 -->|read by| P3["<b>3 · Decide</b> · human<br/>product calls the sources leave open"]:::human
  P3 -->|writes| O3[/"<b>decisions.md</b>: 22 decisions, 13 open questions<br/>✓ every proposal decided or an open question"/]:::art
  O3 -->|read by| P4["<b>4 · Generate</b> · 1 AI agent<br/>one file per question, steps, hand-over mappings, test persons"]:::ai
  P4 -->|writes| O4[/"<b>requirements/onboarding</b><br/>✓ lint.py + run_checks.py"/]:::art
  O4 -->|read by| P5["<b>5 · Verify</b> · code + 3 AI reviewers<br/>run the requirements on persons; review evidence, buildability, privacy"]:::both
  P5 -->|writes| O5[/"<b>reports/</b><br/>✓ 0 unsupported · 0 blocking · 0 over-asked"/]:::art
  P5 -. "findings: writer fixes, rerun" .-> P4
  P5 -. "changes what we ask? the human decides" .-> P3
  classDef src fill:#ece7de,stroke:#8a8275,color:#171512
  classDef art fill:#f7f4ee,stroke:#171512,color:#171512
  classDef code fill:#e6efff,stroke:#2459a8,stroke-width:2px,color:#171512
  classDef ai fill:#f1e8ff,stroke:#7840b5,stroke-width:2px,color:#171512
  classDef human fill:#ffeadf,stroke:#b9481d,stroke-width:2px,color:#171512
  classDef both fill:#eee9ff,stroke:#2459a8,stroke-width:2px,stroke-dasharray:6 3,color:#171512
```

Two kinds of work, deliberately separated:

| Done by AI (judgement) | Done by code (no judgement needed, so no hallucination) |
|---|---|
| reading screenshots, understanding a conversation, merging concepts, proposing decisions, writing labels, reviewing | crawling the calculator, numbering sources, checking quotes are verbatim, coverage, lint, executing conditions, replaying the calculator, fuzzing |

Each AI stage is followed by a code gate it must pass, and each AI stage has an independent AI reviewer
that did not produce the work. **People decide** (stage 3). Agents only propose.

---

## Stages

### 0 · Ingest: make every source citable
**Why:** "proof for every line" needs stable addresses. If sources are not split into units with
ids, an agent can only cite "the meeting", and nobody can check it.

| Source | How | Output | Ref format |
|---|---|---|---|
| S1 Zürich source-tax calculator | `pipeline/ingest/crawl_calculator.js`: Playwright, **exhaustive crawl** of the live Angular app (every option of every question, 1,912 states, 1,010 end states). No AI: the calculator is ground truth, so we explore it mechanically instead of letting a model guess its logic. `calculator_to_md.py` computes for each question the exact condition under which it appears (minimised boolean conditions from the crawl). | `sources/S1-zh-calculator/questions.md`, `tree.md`, `outcomes.md`, `leaves.md` (every end state), `catalog.json`, `crawl.json` | `S1:civilStatus`, `S1:leaf:171` |
| S2 Pension portal screenshots | `portal-transcriber` agent (vision): neutral transcription, every label, option, hint and error verbatim; a second pass re-checks the record against the images | `sources/S2-pension-portal/screens.md` | `S2:P-05.spouse_s_date_of_birth` |
| S3 HR meeting | `transcript_to_turns.py`: PDF → numbered speaker turns | `sources/S3-hr-meeting/turns.md` | `S3:T-38` |

Every source gets a `snapshot.meta` (hash / bundle id / crawl date) so that a change is **detected**, not discovered.

### 1 · Extract: atomic claims, one agent per source
**Why:** separating "what does each source say" from "what do we build" stops one source's wording from
silently overriding another's, and makes each fact individually checkable.

- **In:** one normalised source. **Out:** `work/01-claims/S*.yaml` (format: `pipeline/templates/claims.template.yaml`).
- Agent: `claim-extractor`, run 3× in parallel. Each claim: kind, statement, evidence refs, **verbatim quote**,
  who needs it, confidence, and `supersedes` for corrections (the meeting corrects itself several times).
- **Gate `check_claims.py`:** every quote must appear verbatim in the cited unit (catches invention),
  and every unit of the source (every turn, screenshot, calculator question) must be covered by a claim or
  an explicit "no claim because ..." (catches silently skipped content).

### 2 · Reconcile: one "ask once" model
**Why:** this is where product thinking happens: the same fact asked by three consumers in three
forms becomes one question; conflicts between sources become visible.

- **In:** all claims. **Out:** `work/02-model/`: `concepts.md` (data dictionary with granularity and per-consumer
  representation), `conflicts.md`, `gaps.md`, `decisions-proposed.md`, `exclusions.md`, `claim_map.yaml`.
- Agent: `reconciler`. It walks every person named in the sources through the proposed rules **and** through the
  calculator's outcomes, so cross-source contradictions surface.
- **Gate `check_model.py`:** every claim of every source is mapped to a concept, conflict, gap or exclusion.

### 3 · Decide: the human step
**Why:** some questions are product decisions (granularity, what to do when sources disagree,
what to build while a question is open). Agents must not take them silently.

- **In:** conflicts, gaps, proposed decisions. **Out:** `work/03-decisions/decisions.md`, each entry with status,
  context, decision, reason, sources, and who decided it.
- Anything undecided becomes an **open question with an interim behaviour**, so engineering is never blocked.

### 4 · Generate: the requirements package
**Why:** a fixed format makes the output machine-checkable and reusable for the next process.

- **In:** model + decisions. **Out:** `requirements/onboarding/` in the format defined in
  [`pipeline/templates/SPEC_FORMAT.md`](pipeline/templates/SPEC_FORMAT.md):
  one file per question / derived value / notice (YAML front matter = machine truth, Markdown body = explanation),
  steps in `process.md`, one mapping file per consumer, decisions, open questions, out-of-scope, scenarios.
- Each item answers the brief's checklist: *What? When do we ask? When is it required? What does it depend on? Who needs it?*
- Conditions are written in a tiny, safe expression language, so **they can be executed**.
- Agent: `requirements-writer`, which loops until the deterministic gates are green.

### 5 · Verify: is it complete and correct?
Deterministic (code):

| Check | Catches |
|---|---|
| `lint.py` | format errors; unknown ids; `depends_on` not matching what the conditions actually read; refs that do not resolve; a calculator question neither mapped nor explicitly excluded; **a question that no consumer reads** (over-collection) |
| `run_checks.py`: scenarios | every person from the sources (Julia, Maria, Tomás, Stefan, Daniel, Lena, Marco, ...) is filled through the form; expected derived values, asked / not asked, and consumer payloads |
| `run_checks.py`: calculator replay | for each person liable to source tax, our answers are replayed on the crawled calculator; it must reach an end state. If not, **we ask too little** and the registration would be blocked |
| `run_checks.py`: fuzz | thousands of random employees through the whole form: no consumer field may end up empty, the pension insurance start must be the 1st of a month, the calculator must always complete (every child is walked through the calculator's child block). This covers combinations nobody thought of |
| `verify_d14.py` (example of a claim proven from data) | when a decision rests on a fact about the calculator, the fact is computed from the crawl instead of trusted: "a child who is neither minor nor in first education gives the same result as no child": 60 / 60 end states |
| `mutation_test.py`: **testing the tests** | injects 10 realistic mistakes (Julia's start-date bug, Maria asked tax questions, a typo in a German label, an unmapped calculator question, a photo nobody needs, a fake citation, ...) into a copy of the requirements; every one must make a gate fail. Result: 10 / 10 caught |

Independent AI reviewers (they did not write the requirements):

| Agent | Question | Report |
|---|---|---|
| `evidence-auditor` | does each cited source really say this? was anything in the sources lost? | `reports/evidence-audit.md` |
| `cold-builder` | reading **only** the requirements, what would an engineer have to ask? (target: 0) | `reports/cold-build.md` |
| `privacy-reviewer` | is every question needed, only for those it is asked of, at the coarsest granularity? | `reports/privacy-review.md` |

Findings go back to the writer. Anything that changes what we ask, of whom, or when goes back to the human first.

---

## How it stays correct over time
- **Detect:** `snapshot.meta` per source; `make crawl` re-crawls the calculator and `make diff-sources` shows the diff
  in questions, conditions and outcomes.
- **Localise:** claims cite units, requirements cite claims' evidence. `grep` on a changed ref gives the impact set;
  `depends_on` / `used_by` give the ripple.
- **Re-prove:** the same gates run again. A removed calculator question fails lint (dangling mapping); a new one fails
  lint (unmapped) **and** the replay (calculator asks something we do not answer). A changed rule shows up in the scenarios.
- **Review the change, not everything:** `git diff requirements/` is the change for engineering, with its evidence.
- Step by step: `.claude/commands/source-changed.md`.

## Repository map
```
CLAUDE.md                     orchestration rules for Claude Code
.claude/agents/               the 7 agents (one file each: role, input, output, rules)
.claude/commands/             /run-pipeline, /source-changed
pipeline/ingest/              stage 0 scripts (crawler, converters)
pipeline/checks/              deterministic gates (claims, model, lint, scenarios/replay/fuzz)
pipeline/templates/           the contract (SPEC_FORMAT.md) and templates for every artefact
sources/raw/                  original inputs
sources/S1-*/ S2-*/ S3-*/     normalised, citable sources (generated)
work/01-claims/               stage 1 output
work/02-model/                stage 2 output
work/03-decisions/            stage 3: the human's decisions
requirements/onboarding/      stage 4 output: THE DELIVERABLE
reports/                      stage 5 reviewer reports
pipeline/render/              index tables + the clickable prototype generator
prototype/index.html          generated clickable prototype (one file, offline)
```

## Running it
Requirements: Claude Code, Node 18+ with Playwright (Chromium), Python 3.10+ with PyYAML, `pdftotext`.
Network: `www.zh.ch`, `www.services.zh.ch`.
```
make ingest          # stage 0 (deterministic part)
claude               # then: /run-pipeline onboarding
make verify          # all deterministic gates
```
