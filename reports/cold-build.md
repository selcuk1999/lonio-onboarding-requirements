# Cold-build review: onboarding (stage 5, round 2)

Reviewer: `cold-builder`. Read only `requirements/onboarding/`, `pipeline/templates/SPEC_FORMAT.md` and
`.claude/agents/cold-builder.md`. Scope applied: D-20 / X-06. Invitation, login, save/resume, the HR view and
delivery are platform capabilities, so they are judged only by whether the **interface** to them is specified.
Items in `process.md` "Builder defaults" are treated as the builder's choice.

## Build plan (sanity check that the package is buildable)
- **Steps and order:** `start` → `personal` → `address` → `family` → `tax_status` (`lives_in_switzerland`) →
  `source_tax` (`source_tax_liable`) → `finish`. A step is skipped when `show_when` is false or it has nothing
  visible (`process.md`).
- **Inputs:** 33 questions plus 1 notice. All have a label, type, options (enums), `ask_when` and
  `required_when` (always `true` when asked). Per-child questions use `parent_list: children`, and their
  expressions resolve against the entry first (SPEC §3).
- **Validation:** none per item. Only the type checks apply: real calendar date, `DD.MM.YYYY`. Free text is
  trimmed, max 100 characters. Error texts are builder defaults.
- **Derived values (8):** all have executable `compute`. `source_tax_liable` has a documented `false` while the
  resident has not yet answered (README and its own file).
- **Payloads:** `hr_employer` (16 targets, 6 conditional), `pension_fund` (7, portal order) and `zh_source_tax`
  (22 calculator questions, with German question text, section and options, and `for_each` per child). The HR
  task list is the `HR:task_*` values plus the D-21 "Update <consumer>" diff tasks, whose names are builder
  defaults.
- **Platform interface:** inputs are the e-mail address (platform only) and an optional planned first working
  day. Outputs are the three payloads and the task list on every confirmation.
- **Edits:** allowed until 23:59 Europe/Zurich on the day before the `first_working_day` of the last confirmed
  version. Each confirmation re-evaluates everything, diffs against the last confirmed payloads and emits
  "Update <consumer>" tasks.
- **Open questions:** all 13 have interim behaviour that is already in the items and outputs. I would build the
  interim behaviour as written.

Everything in this plan was derivable from the package without asking anyone.

## 1. Blocking questions
**None.** Every remaining unclear point has a reading that the package supports and that I can defend from its
own text. Those points are listed in section 2 as risks.

## 2. Ambiguities I would resolve myself (risks)
1. **Is the HR task list cumulative across confirmations?** (`process.md` "Interface with the Lonio platform",
   Outputs row "HR task list"; "Changes after submission"; Builder default "HR tasks")
   - Reading A (my choice): each confirmation hands over the currently applicable `HR:task_*` values plus only
     the "Update <consumer>" tasks created by *this* confirmation's diff. Update tasks are events, and the
     platform keeps earlier ones until HR ticks them off (X-06).
   - Reading B: the list is a full replacement, so it must repeat every earlier unticked Update task.
   - Risk: if the platform implements "replace the list" under reading A, an earlier Update task disappears.
     That repeats Julia's missed fund update (S3:T-26), the case D-21 exists to prevent. The Builder default
     ("a task whose text is unchanged keeps its ticked state") hints at replace-and-match but says nothing about
     tasks missing from the new list.
   - Suggested fix: one sentence in the interface stating that Update tasks are append-only events, and that
     only `HR:task_*` values reflect the current state.
2. **Can a form be submitted for the first time on or after the first working day?** (`process.md` "Changes
   after submission", last bullet: "From the first working day on, the form is read-only for the employee";
   `open-questions.md` OQ-06: "including a form first submitted on or after that day"; OQ intro: "None of these
   blocks ... an employee from submitting the form")
   - My choice: the first submission is always possible. The read-only rule applies only after the first
     confirmation, measured against the confirmed `first_working_day`.
   - Other reading: the whole form locks on the first working day, so a late employee can never submit. That
     would be different software (a date gate before the first submission, and the question of which date to
     use: the HR pre-fill or the entered one).
3. **The data shape of the platform interface is not fixed.** (`process.md` "Interface with the Lonio platform")
   - The logical content is specified (target → value, order, when). The serialization is not: JSON keys, how a
     `zh_source_tax` entry carries `target` / `question_de` / `section_de` / `value`, how expanded per-child
     targets are keyed (`S1:child-1__childGroup`), and how the task list is represented.
   - Also missing from the inputs: what the questionnaire gets back from the platform to resume a draft and to
     compute the D-21 diff (the last confirmed answers and payloads), and the employee/case identifier the
     payloads are correlated with.
   - My choice: a JSON document per hand-over, `{payloads: {hr_employer: [...], pension_fund: [...],
     zh_source_tax: [...]|null}, tasks: [...]}`, with entries in mapping order. The questionnaire stores the
     last confirmed answer set and payloads through the platform's save capability.
4. **Payload order for several children** (`outputs/zh_source_tax.md`: "in the order of the mappings below (=
   calculator order)" combined with `for_each`)
   - Taken literally, mapping order groups by question (childGroup for child 1, child 2, then
     childInSameHousehold ...).
   - My choice: one block per child (`child-1__*` complete, then `child-2__*`), because the calculator adds
     children block by block ("Ein weiteres Kind erfassen").
5. **`HR:source_tax_next_step` is not a task.** (`outputs/hr_employer.md`)
   - It reads like an instruction ("Run the Zurich source-tax calculator ..."), but the task list includes only
     `HR:task_*` targets.
   - My choice: keep it as a payload value, not a task (tasks = exceptions and follow-ups).
   - Its text also points HR to a repository path ("outputs/zh_source_tax"), which means nothing to HR. I would
     keep it verbatim because it is a requirement value.
6. **The HR pre-fill changes after the employee has started or submitted.** (`process.md` interface;
   `first_working_day`)
   - My choice: the pre-fill is applied only while the field has never held a value. A later change to HR's
     planned date does not touch the employee's draft or confirmed answer.
7. **An unconfirmed edit when the edit window closes.** (`process.md` "Changes after submission")
   - My choice: discard the edit draft. The last confirmed version stays authoritative and nothing is handed
     over.
8. **Date entry tolerance.** (README "Types"; Builder default "Dates")
   - My choice: accept `D.M.YYYY` and `DD.MM.YYYY` with exactly a 4-digit year, normalize the display to
     `DD.MM.YYYY`, and reject anything else with the given error text.
9. **The explicit "no children" answer** (`fields/children.md`; Builder default "Children list")
   - My choice: store it as `[]` plus a stored flag, so the draft can tell "untouched" (`None`) from "none". The
     summary shows "I have no such children". An unanswered list gets "Please answer this question."

## 3. Contradictions between files
1. **Read-only rule vs late first submission:** `process.md` ("From the first working day on, the form is
   read-only") against OQ-06 ("a form first submitted on or after that day") and the OQ intro (nothing blocks
   submitting). See ambiguity 2.
2. **Builder default about the HR view vs X-06:** `process.md` Builder default "HR tasks" (ticked state) and
   "Names of the update tasks" are fine. But the ticked-state rule describes HR-view behaviour, which X-06
   assigns to the platform. It is harmless as long as it is read as a recommendation to the platform.
3. **Reverse `used_by` lists are incomplete for item → item dependencies**, while `depends_on` is complete. For
   example:
   - `lives_in_switzerland.used_by` omits `has_c_permit` and `spouse_lives_in_switzerland`.
   - `source_tax_liable.used_by` omits `residence_certificate_provided`, `daily_return_reasonable`,
     `proof_non_return_days_over_60` and `non_return_days_over_45`.
   - `residence_country_group.used_by` omits `daily_return_reasonable`, `proof_non_return_days_over_60` and
     `non_return_days_over_45`.
   - `is_swiss.used_by` omits `spouse_lives_in_switzerland`.
   - `daily_return_germany.used_by` omits its two follow-ups.
   - `daily_return_liechtenstein.used_by` omits `non_return_days_over_45`.
   - `spouse_lives_in_switzerland.used_by` omits `spouse_has_c_permit`.
   - Per-child items list only `zh_source_tax`.

   This does not block the build: I derive the dependency graph from `depends_on`. But anyone who uses `used_by`
   for re-evaluation order or impact analysis gets a wrong graph.
4. **README index "Used by" for `bring_permit_reminder` = `hr_employer`**, while the notice file says it
   "produces no value in the `hr_employer` payload". This is cosmetic.

## 4. Missing pieces
- **Interface:** the payload and task serialization, the case identifier, and the input of the last confirmed
  version and draft from the platform (see ambiguity 3).
- **Country list:** the source of the English country names and whether non-ISO-assigned codes (e.g. Kosovo
  `XK`) are offered. This is a builder default, but no fallback is given for an employee whose country is not in
  ISO 3166-1.
- **Over-length free text:** no error message (the builder default only says "maximum 100 characters"). I would
  enforce it with an input limit, so no message is needed.
- **"Remove" child:** whether it asks for confirmation (it discards all of that child's answers, OQ-13).
  Builder's choice.
- **Hand-over failure:** what the employee sees if delivery to the platform fails. This is platform-side (X-06),
  but the "Thank you" text assumes success.

## 5. Summary
- **Blocking questions: 0.** The package can be built without asking anyone. Every question, option, visibility
  and required rule, derived value, payload value and format is specified; all 13 open questions have interim
  behaviour; and the D-20 interface states the logical inputs and outputs.
- Top risks to settle cheaply before or during the build:
  1. Whether Update tasks are append-only events or part of a replaceable list. If they are replaced, the Julia
     error can come back.
  2. The late first submission vs the read-only rule (process.md vs OQ-06).
  3. A concrete data contract with the platform (serialization, the last confirmed version as input, the case
     identifier).
