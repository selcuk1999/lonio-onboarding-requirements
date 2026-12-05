# Video outline (~5 min)

## 0:00–0:30 · The problem in one sentence
"Agents can build anything, but not what nobody wrote down. So I built a pipeline whose output an agent can
build from without asking a question, and where every line has proof."
Show `requirements/onboarding/README.md` (index table) for 5 seconds: this is the deliverable.

## 0:30–2:30 · How the pipeline works and why (show the README diagram)
1. **Ingest, make sources citable.** The calculator is real, so I did not let an AI guess it: a crawler clicked
   every branch (1,912 states, 1,010 results). Open `sources/S1-zh-calculator/questions.md`: each question with the
   computed condition for when it appears. Transcript becomes numbered turns, screenshots become a verified transcription.
2. **Extract claims, one agent per source.** Each claim has a verbatim quote; code checks the quote really is in that turn
   and that every turn is covered. Show one claim with `supersedes`: Anna corrects herself 4 times about source tax.
3. **Reconcile.** One agent sees all sources: ask once, minimal data (Swiss yes/no instead of nationality, church yes/no
   instead of confession), conflicts. Show the Liechtenstein conflict: HR says she pays source tax; the calculator says
   "Grundsätzlich keine Quellensteuerpflicht" if she commutes daily.
4. **Human decides.** Agents propose, I decide: 22 decisions, each with options, reason, source.
5. **Generate.** Fixed format, YAML for machines and Markdown for people; conditions are executable.
6. **Verify, AI and code.** Code: lint, every person from the sources as a test (Julia, Maria, Tomás, ...), the calculator
   replay, 3,000 random employees. Three independent agents: evidence auditor, an engineer who may only read the
   requirements (cold-builder), privacy reviewer. Round 1 found real issues (e.g. invented validation rules), fixed in round 2.
   **Testing the tests:** `make mutation`, 10 injected mistakes, 10 caught. (Run it live if time allows.)

## 2:30–4:30 · A source changes tomorrow
Walk through `/source-changed` (`.claude/commands/source-changed.md`):
- **Detect:** every source has a fingerprint. For the calculator, a cheap bundle-hash check, then re-crawl;
  `make diff-sources` shows exactly which question, option or result changed.
- **Example 1, the calculator adds a question.** Re-extract S1 only. Lint fails at once: "calculator question X is neither
  mapped nor not_mapped", and the replay fails: "calculator asks X but we have no answer". The pipeline will not go green
  until the requirement exists, so a missing question cannot slip through.
- **Example 2, Anna changes a rule** (e.g. C-permit holders also do source tax). New meeting → new turns → new claim that
  *supersedes* the old one. `grep S3:T-38 requirements/` gives the affected items; `depends_on` / `used_by` give the
  ripple. Maria's scenario now fails until the rule and the scenario are updated deliberately.
- **Example 3, a new source** (e.g. AHV). Write its ingest step (citable refs, fingerprint), add a consumer and an
  output file. The same format and gates apply: the structure is reusable.
- **What I check myself:** only the new conflicts and decisions, plus the `git diff requirements/`.
- **How I know it is correct again:** all gates green (claims, model, lint, scenarios, replay, fuzz, mutation),
  reviewers with 0 blocking findings, and each changed line traces to the changed source unit.

## 4:30–5:00 · Limits and next step
Proven vs reviewed (LIMITATIONS §1): code proves completeness and consistency; meaning is reviewed, not proven.
Next: a different model for the reviewers, a stage runner with caching (Agent SDK), and the real closing step:
an agent builds the form and the same scenarios run against the UI.
