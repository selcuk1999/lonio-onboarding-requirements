# Video script (about 5 minutes)

What the 5-minute video would show, as a script: what to say, and what is on screen.
About 780 spoken words: 5 minutes at a brisk pace (about 155 words a minute).

Live pages used on screen:
- Pipeline and question map: https://selcuk1999.github.io/lonio-onboarding-requirements/docs/pipeline-flow.html
- Prototype: https://selcuk1999.github.io/lonio-onboarding-requirements/prototype/

---

## 0:00 – 0:30 · The problem

**Screen:** README, top.

> The task: decide what we ask a new employee during onboarding. Which information, in which order, under which
> conditions, and who needs it. The sources are a live tax calculator, seven portal screenshots and an HR meeting.
> They overlap, they contradict each other, and they will change. So I did not write the requirements by hand. I built
> a pipeline that produces them, with proof for every line, and that can produce them again when a source changes.

## 0:30 – 1:45 · The pipeline

**Screen:** pipeline diagram (section 1 of the diagram page). Point at each stage.

> Six stages. Blue is code, violet is AI, orange is a human.
>
> **Ingest.** Code makes every source citable. The Zurich calculator is not read by an AI: a crawler clicks through
> every path, 1,912 states. So its logic is observed, not guessed. The meeting is split into numbered turns, and the
> screenshots are transcribed word for word.
>
> **Extract.** One agent per source writes every fact as a small claim with a verbatim quote. Code then checks that
> every quote really exists and that nothing in a source was skipped.
>
> **Reconcile.** One agent merges the facts into one model: ask once, use everywhere. It lists conflicts and gaps.
>
> **Decide.** Here a person decides. The agents only propose. 22 decisions; whatever is still open gets an interim
> behaviour, so nobody is blocked.
>
> **Generate.** One agent writes the requirements in a fixed format: one file per question, with the conditions in a
> small language that can be executed.
>
> **Verify.** Code runs the requirements on 27 test persons and 3,000 random ones, and three independent agents review
> the evidence, whether an engineer could build it without questions, and privacy.

## 1:45 – 2:45 · What comes out

**Screen:** diagram page, section 2: click Maria, then Tomás, then Stefan. Then section 3, click "Liable for source tax".

> This is what the requirements say, as a picture. Each person's route is computed from the requirement files.
>
> Maria has a C permit: she is not liable for source tax, so she never sees the tax questions. Tomás is Brazilian with
> a B permit, but his wife is Swiss and lives here: the spouse exception applies, also not liable. Stefan is Swiss but
> lives in Konstanz: living abroad means always liable, so he gets the German cross-border questions, and the calculator
> gives tariff A0N.
>
> Here is every question: when it is asked, and who needs it. We ask facts, like "Swiss? C permit?", and compute the
> conclusion. Each question is linked to its evidence.

## 2:45 – 3:15 · How we know it is right

**Screen:** prototype: load Julia, then "Run all 27 scenarios".

> The prototype is generated from the same files. Julia moved her start to the 15th of March, and her pension
> insurance starts on the 1st of April, by rule. All 27 test persons pass. Their expected outcomes come from the
> sources, not from the requirements, so a wrong rule turns red. And to test the tests, I inject ten typical mistakes:
> all ten are caught.

## 3:15 – 4:30 · When a source changes

**Screen:** diagram page, section 5.

> Sources change. Every line cites its source, so a change points straight at the files that depend on it.
>
> **A question is added to the calculator.** The re-crawl shows it. Two checks turn red: lint says the question is not
> mapped, and the replay says the calculator now asks something we do not answer. Extract, reconcile, a decision if
> needed, generate, and the checks are green again.
>
> **A question is removed.** Lint finds a mapping to a question that no longer exists. If no one else needs our question,
> lint flags it as over-asking, and it goes.
>
> **A rule changes.** Say C-permit holders now pay source tax. The new meeting is ingested, the old claim is
> superseded, and Maria's test turns red. A person confirms the new rule, then everything is green again.
>
> **A new condition.** Say the portal adds "registered partnership". The new screenshot is transcribed, the open
> question about it closes, and the HR task disappears.
>
> **A new source,** for example a payroll system. It gets its own ingest step and its own claims. Reconcile merges it
> into the same model, so a question it shares with the others is still asked once. Every check applies as before.
>
> In each case, the git diff of the requirements is the change for engineering, with its evidence.

## 4:30 – 5:00 · Limits and close

**Screen:** LIMITATIONS.md.

> The limits. The checks prove that nothing is invented, nothing is lost and nobody gets blocked. Whether a source was
> understood correctly is reviewed, not proven. Only one child was crawled in the calculator, and the portal is known
> only from screenshots.
>
> Next I would add a second model as a reviewer and a scheduled re-crawl. But the core holds: the requirements are
> traceable, they can be executed, and they become correct again when a source changes.
