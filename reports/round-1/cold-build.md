# Cold-build review — onboarding

Reviewer: `cold-builder` (stage 5). Read only `requirements/onboarding/` and `pipeline/templates/SPEC_FORMAT.md`.
Question asked: could I build the onboarding form, its validation, its visibility logic, the computed values and
the three hand-overs without asking anyone?

**Answer: not yet. 3 blocking questions.** The form itself (7 steps, 35 questions incl. the 9 per-child questions, 8 derived values, 1 notice,
expressions, mappings) can be built from the package. What I cannot build without asking is everything around it:
how people get to the form and how HR receives and edits the results, the post-submission edit flow, and the
German question texts the calculator hand-over must show.

## Build plan derived from the package (for reference)

- **Screens:** `start` → `personal` → `address` → `family` → `tax_status` (if `lives_in_switzerland`) →
  `source_tax` (if `source_tax_liable`) → `finish`. Questions in `order`, `ask_when` re-evaluated on every change,
  hidden answers deleted, Back / Next, Next validates required + `validation`, save on every Next.
- **Inputs:** string (6), date (3), boolean radios without default (19 incl. per child), enum (5), country (1),
  list (1, with 9 per-child item fields).
- **Computed:** `lives_in_switzerland`, `residence_country_group`, `tax_civil_status`, `pension_civil_status`,
  `source_tax_liable`, `has_children`, `insurance_start_date`, `tax_income_type`, all as written in front matter.
- **Payloads:** `hr_employer` (16 mappings incl. 4 conditional tasks/notes), `pension_fund` (7 mappings),
  `zh_source_tax` (22 mappings, `child-N__` per list entry), all executable with the expression language.
- **Open questions:** all 12 have an interim behaviour that is expressed in front matter (`when:` on mappings, HR
  task values). I would build those exactly as written; none of them blocks the form.

---

## 1. Blocking questions

### B-1 — How the employee reaches the form, and where HR pre-fills, receives and works with the results
- **What is unclear:** the package specifies the employee form but no HR-facing surface and no access model.
  Three things depend on one:
  1. HR "may have pre-filled a planned date" for `first_working_day` (D-11), but there is no item, screen or input
     through which HR enters that date, and no invitation step that would carry it.
  2. "Answers are saved on every Next, so the employee can leave and come back": this needs an identity per
     employee (invitation link / token / login), which is not specified.
  3. The HR summary is "available to HR once the employee has submitted the form", tasks are "shown as an open
     task that HR can tick off", and the fund sheet is "for HR to enter by hand": the channel and format (HR
     screen with a list of employees? e-mail? PDF? export file?) are not specified.
- **Where:** `process.md` (step 1 text, "Navigation and saving", "Completion and hand-over");
  `fields/first_working_day.md` (`help`, "Depends on"); `outputs/hr_employer.md` ("Hand-over (interim)");
  `outputs/pension_fund.md` ("Hand-over (interim)"); `README.md` "Outputs" table; OQ-10.
- **Reading A:** a small web application with an HR back office: HR creates an onboarding case (name/e-mail,
  planned first working day), the employee gets a personal link, HR sees a list of cases with the HR summary,
  the registration sheet, the calculator answers and tickable tasks.
- **Reading B:** an employee-only form (no HR UI): no pre-fill, the employee resumes via a saved-draft link, and on
  submit a document (e-mail / PDF) with the three hand-overs and the task list is sent to an HR mailbox; "tick off"
  happens outside the product.
- These lead to entirely different software (auth, data model, HR UI vs. document generation).

### B-2 — Changes after submission: who edits what, through which UI, under which rules
- **What is unclear:** `process.md` "Changes after submission" / OQ-06 say the employee *and* HR can change
  `first_working_day` "until that day", and HR changes "other answers" on request, regenerating outputs and creating
  tasks. Not specified:
  - how a submitted employee gets back to the field (re-open the whole form? a dedicated "change start date" page?);
  - whether "until that day" is inclusive, and what happens if the form is submitted on or after that day;
  - whether HR edits go through the same visibility / required / validation rules. Example: HR changes
    `civil_status` from `single` to `married` → `spouse_date_of_birth` (and possibly `spouse_lives_in_switzerland`,
    `spouse_has_income`) become required; HR cannot answer them. Does the case go back to the employee, or may HR
    save an incomplete case?
  - whether an HR task that was ticked off is recreated when outputs are regenerated, and whether "Re-run the Zurich
    source-tax calculator" is created when the *set* of calculator answers changes (e.g. becomes not applicable).
- **Where:** `process.md` "Changes after submission"; `open-questions.md` OQ-06; `outputs/hr_employer.md` notes;
  `outputs/pension_fund.md` notes ("The sheet is regenerated whenever an answer changes").
- **Reading A:** after submission the employee sees a read-only page with only `first_working_day` editable until
  the day before (exclusive); HR edits any answer through the same wizard with full rules, and a newly required
  question re-opens the case to the employee.
- **Reading B:** only HR edits after submission (the employee calls HR); HR uses a free-form edit screen without
  visibility rules; outputs are regenerated as-is, missing values show as gaps.
- Different state machine (draft / submitted / re-opened), different permissions and different HR UI.

### B-3 — The calculator hand-over must show German question texts that are not in the package
- **What is unclear:** `outputs/zh_source_tax.md` "Hand-over (interim)" requires, per answer, "question name, German
  question text and the exact German option label", and says values come from
  `sources/S1-zh-calculator/questions.md`, a file the build agent may not read. The German question texts are only
  scattered in item bodies (not in front matter), and some are incomplete or ambiguous:
  - `withChildren`: `fields/children.md` gives "Leibliche oder adoptierte Kinder ...?", `derived/has_children.md`
    gives "Leibliche oder adoptierte Kinder der Person (oder der Ehegatten bzw. Partner)?", OQ-09 gives two other
    variants ("... der Person oder der Ehegatten bzw. Partner?" / "... der Person?") and says which one is shown is
    unknown;
  - `child-N__parentalCareCustody` and `child-N__parentalCare` are both described as "Elterliche Sorge";
  - `child-N__custody` is described only as "Geteiltes Sorgerecht", which is also an option label of
    `parentalCareCustody`;
  - `centerOfLife__country` is "Wohnsitzstaat", `civilStatus` "Zivilstand", `religiousAffiliation` "Konfession":
    unclear whether these are the full calculator texts or short names.
- **Where:** `outputs/zh_source_tax.md` (Purpose, "Hand-over (interim)"; mappings have no question-text key);
  item bodies "Who needs it"; OQ-09.
- **Reading A:** show only the calculator question name (`S1:...`) and the option label; omit question text.
- **Reading B:** hard-code a German question text per mapping, taken from the item bodies, accepting that some are
  abbreviated or possibly wrong.
- HR clicks through the calculator with this list, so a wrong or missing text is a user-facing defect. The package
  should carry an exact `question_text` per mapping (or explicitly drop the requirement).

---

## 2. Ambiguities I would resolve myself (risks)

1. **"I have no such children" (`fields/children.md`, `process.md` completion).** Not an item, so no storage key.
   I would store a boolean flag next to the list; ticking it is only enabled while the list is empty (adding a child
   unticks it); `children = []` when ticked, `None` when untouched. Error when neither: "Please answer this
   question." Labels for "Add a child", "Remove", the entry heading ("Child 1") and a maximum number of children are
   not given; I would use those texts and no maximum.
2. **Date validation beyond `date_of_birth < first_working_day`.** No range for `first_working_day` (past dates
   allowed? how far ahead?), no plausibility for `date_of_birth` (minimum age, year > 1900) or for
   `spouse_date_of_birth` (in the past). I would add none beyond the spec, so 01.01.0001 is accepted.
3. **Summary page (`finish`).** "Read-only summary of all answers" with the notice "next to the confirmed first
   working day" (but the notice has `order: 10` in step `finish`). Not specified: grouping by step, how per-child
   answers and booleans are rendered (I would use step titles, question labels, "Yes"/"No", "Child 1 …"), whether
   derived values (insurance start) are shown, whether there are "Edit" links per step, and the confirmation text
   after "Confirm and submit".
4. **Free-text fields.** No maximum length, trimming or "whitespace only = empty" rule for name and address strings;
   no rule that `-` is the only accepted placeholder for the house number. I would trim, treat blank as empty, cap at
   100 characters. Country list: language (English names assumed), sort order, and which ISO list (e.g. `XK`) are not
   given.
5. **HR task lifecycle.** `HR:task_cross_border_followup` fires for any answer to `non_return_days_over_45`
   (including "Yes" → tariff A0N), which I would build as written. The pension sheet includes "the open HR tasks
   from `outputs/hr_employer.md`": all tasks or only the pension ones (`task_pension_canton`,
   `task_pension_civil_status`, `partner_date_of_birth`, insurance-start update)? I would include only pension ones.
6. `source_tax_liable` for a resident who has not answered `is_swiss` yet: front matter returns `False`, while
   `README.md` says derived values are `None` while their inputs are missing. Front matter wins (I would return
   `False`); it does not change the UI because `source_tax` comes after `tax_status`.
7. `has_children` with `children == None`: `len(None)` is undefined in the expression language; I would return
   `None` per the README convention.
8. Back navigation after a change that hides a whole step (e.g. country changed from CH to DE while on
   `source_tax`): I would recompute the step list and jump to the next visible step; not specified.
9. Steps without required questions that become visible later (e.g. `source_tax` appearing after `has_c_permit`
   is answered "No") rely on Next ordering; no explicit rule that the employee cannot reach `finish` with an
   unvisited required step (I would validate all visible steps again on "Confirm and submit").
10. Language of the HR summary and the fund sheet: English labels for HR, portal labels for the fund, German for the
    calculator; assumed, not stated for the HR summary headings.

## 3. Contradictions between files

1. `notices/bring_permit_reminder.md` has `used_by: [hr_employer]`, but `outputs/hr_employer.md` has no mapping for
   it (HR receives nothing about the reminder).
2. `derived/source_tax_liable.md` body ("false while a resident has not yet answered …") vs `README.md` conventions
   ("derived values are `None` while the answers they need are missing").
3. `withChildren` question text: three different versions in `fields/children.md`, `derived/has_children.md` and
   OQ-09 (see B-3).
4. `fields/child_has_custody.md` and `fields/child_custody_type.md` both name the calculator question "Elterliche
   Sorge"; `fields/child_shared_custody.md` names its question "Geteiltes Sorgerecht", identical to an option label in
   `outputs/zh_source_tax.md` (`parentalCareCustody`).
5. `outputs/zh_source_tax.md` result notes: "Liechtenstein results carry the second line 'Unter Vorbehalt des
   Doppelbesteuerungsabkommens' (S1:leaf:125, S1:leaf:217)" while `fields/non_return_days_over_45.md` describes
   S1:leaf:217 as "Tarif: A0N"; `HR:liechtenstein_result_note` only mentions the reservation for "no liability".
   Unclear whether the reservation also applies to a Liechtenstein tariff result.
6. `outputs/zh_source_tax.md` says "Every value is an exact option label from
   `sources/S1-zh-calculator/questions.md`", a file outside the package; the build agent cannot verify it.
7. `process.md` step `finish` says the reminder is shown "next to the first working day", but `first_working_day`
   belongs to step `start`; the summary layout is the only place this can happen and it is not specified.

## 4. Missing pieces

- HR input for the planned first working day (no item, no screen) — B-1.
- Access / identity / invitation model and resume mechanism — B-1.
- Format and channel of the HR summary, fund registration sheet and calculator list — B-1.
- Post-submission edit UI, lock rule ("until that day" inclusive?) and HR edit rules — B-2.
- German question text per calculator mapping — B-3.
- List control labels ("Add a child", "Remove", entry heading), maximum entries, error text for an untouched list.
- Range validation for `first_working_day` and `spouse_date_of_birth`; plausibility bounds for `date_of_birth`.
- String length limits and trimming rules.
- Confirmation screen text after "Confirm and submit"; what the employee sees when re-opening a submitted form.
- Country list definition (locale of names, ISO list version, sort).
- Data retention for submitted cases (only "we keep no data that is not needed" for hidden answers).

## 5. Summary

- **Blocking questions: 3** (B-1 access and HR surface, B-2 post-submission edits, B-3 German question texts).
- The core form logic is complete and executable: every question has a label, type, options, `ask_when`,
  `required_when`; every derived value and every consumer value is an expression; open questions all carry an
  interim behaviour; 27 scenarios cover the personas and branches. The gaps are at the product boundary (who
  operates what, where results go), not in the questionnaire.
- Target is 0; not met.
