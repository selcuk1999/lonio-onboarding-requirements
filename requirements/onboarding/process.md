---
id: onboarding
actor: new employee
steps:
  - id: start
    title: "Your start date"
    show_when: "true"
    purpose: "Confirms the first working day, HR's \"number one thing\" (S3:T-24); the pension insurance start is computed from it (D-11). Independent of everything else, so it comes first (D-17)."
  - id: personal
    title: "About you"
    show_when: "true"
    purpose: "Name and date of birth, needed by the pension fund for everybody (S2:P-01) and by HR for post (S3:T-13, S3:T-14)."
  - id: address
    title: "Your home address"
    show_when: "true"
    purpose: "The home address is the postal address for HR (S3:T-14) and decides where the employee lives (D-07), which decides who sees the tax-status questions and which cross-border questions apply (S3:T-48). The canton for the pension fund is asked here for residents of Switzerland (D-15)."
  - id: family
    title: "Family"
    show_when: "true"
    purpose: "Civil status for everybody (pension fund, S2:P-01.civil_status) and the spouse's date of birth (S2:P-05). Must come before the tax-status step because the spouse exception and the calculator branch depend on it (D-17)."
  - id: tax_status
    title: "Citizenship and permit"
    show_when: "lives_in_switzerland"
    purpose: "Decides whether the employee must answer the source-tax questions (`source_tax_liable`) before any of them is shown (S3:T-08; D-03). Skipped entirely for people living abroad, who are always liable (D-01, D-04)."
  - id: source_tax
    title: "Source tax"
    show_when: "source_tax_liable"
    purpose: "The answers the Zurich calculator needs (S3:T-12), only for liable employees (D-03): church, spouse's income, children, cross-border questions."
  - id: finish
    title: "Summary and confirmation"
    show_when: "true"
    purpose: "Summary of all answers, the permit reminder (D-18, S3:T-42) on this final page, and the confirmation that submits the form."
completion: "The employee has answered every question that is shown and required (for `children`: either added at least one child or stated explicitly that there are no such children), has seen the summary and has confirmed. Then the payloads of `hr_employer`, `pension_fund` and (if `source_tax_liable`) `zh_source_tax` are produced and handed to the platform with the HR task list (D-20)."
---

## Purpose
The onboarding form asks a new employee of Muster AG for everything HR, the pension fund (Pensionskasse Muster)
and the Zurich source-tax calculator need, once (S3:T-03). Every question is asked only of the people whose answer
a consumer reads, and only in the granularity the consumer needs. The employee fills it in; the results are the
consumer payloads described in `outputs/`.

**What this package specifies (D-20):** the questionnaire (steps, questions, their order, visibility, required
rules), the derived values, and the data handed to each consumer, plus the HR task list. Invitation, login,
saving / resuming, the HR view and the delivery of the payloads are Lonio platform capabilities (out of scope,
X-06); the boundary is the section "Interface with the Lonio platform" below.

## Steps
The order is decided (D-17): each step only needs answers from earlier steps.

1. **start** — `first_working_day`. If HR gave a planned date (platform input, see the interface), it is
   pre-filled; the employee confirms or corrects it (D-11).
2. **personal** — `first_name`, `last_name`, `date_of_birth`.
3. **address** — `address_street`, `address_house_number`, `address_postcode`, `address_town`, `address_country`,
   then `canton` if the country is Switzerland. The country determines `lives_in_switzerland` and
   `residence_country_group` (derived, never asked).
4. **family** — `civil_status`; `spouse_date_of_birth` if married or in a registered partnership.
5. **tax_status** (only if living in Switzerland) — `is_swiss`; `has_c_permit` if not Swiss; the three spouse
   questions if not Swiss, no C permit and married / partnered, residence of the spouse first (D-06). This step
   determines `source_tax_liable`.
6. **source_tax** (only if `source_tax_liable`) — `church_member`; `spouse_has_income` if married / partnered;
   `children` (list, with per-child questions); for residents of Germany `daily_return_germany` and its
   follow-ups; for residents of Liechtenstein `daily_return_liechtenstein` and its follow-up.
7. **finish** — read-only summary of all answers, the notice `bring_permit_reminder` (if shown; on this final
   page, D-18), and the confirmation that submits the form.

## Questionnaire logic (product requirements)
These rules follow from the format contract (`pipeline/templates/SPEC_FORMAT.md` §2–§3) and the items; build them
exactly.
- Inside a step, questions are shown in `order`. A question is shown exactly while its `ask_when` is true,
  re-evaluated on every answer change. A step whose `show_when` is false, or that has no visible question or
  notice, is skipped.
- `required_when` is evaluated only for shown questions. The form can be submitted only when every shown
  question whose `required_when` is true has an answer, in every visible step (also steps that became visible
  after the employee passed them), and every `validation` rule of a shown question holds.
- A question that is not shown has the value `None` in every expression and never appears in a payload. What
  happens to its earlier stored answer is OQ-13 (interim: discard it).
- `children` (type `list`): each entry gets its own per-child questions (`item_fields`), with the same rules.
  The calculator needs a "Ja" / "Nein" for withChildren (S1:withChildren), so an untouched list is not an answer:
  the employee must add at least one child or state explicitly that there are no such children; only then is the
  empty list a valid answer (`has_children` = false).
- Types and storage: `date` is a real calendar date, stored as ISO `YYYY-MM-DD` and shown as `DD.MM.YYYY`;
  `boolean` is Yes / No; `enum` stores the option `value` and shows its `label`; `country` stores the
  ISO 3166-1 alpha-2 code (see `README.md`, Conventions).

## Interface with the Lonio platform (D-20)
The platform invites the employee, identifies them, saves and resumes drafts, shows HR its view and delivers the
payloads (X-06). The questionnaire exchanges exactly this with it:

**Inputs from HR (via the platform), per employee**
| Input | Used for | Required |
|---|---|---|
| employee e-mail address | invitation and access, by the platform only; not a question, not in any payload | the platform's concern |
| planned first working day (date) | pre-fill of `first_working_day`; the employee confirms or corrects it (D-11) | optional ("pre-filled by HR where available", D-11): without it the field starts empty |

The questionnaire reads no other input from HR. The payloads always contain the date the employee confirmed,
not the pre-filled one.

**Outputs to the platform, per employee**
| Output | Content | When |
|---|---|---|
| `hr_employer` payload | the values of `outputs/hr_employer.md` (target → value) | on every confirmation |
| `pension_fund` payload | the values of `outputs/pension_fund.md`, in portal order | on every confirmation |
| `zh_source_tax` payload | the values of `outputs/zh_source_tax.md`, in calculator order, each with its German question text and option label | on every confirmation, only when `source_tax_liable` |
| HR task list | every `HR:task_...` value of the `hr_employer` payload that applies, plus the "Update <consumer>" tasks of D-21 | on every confirmation |

"Confirmation" = the employee confirms the form on the `finish` step: the first submission, or a later edit
(D-21). How the platform shows these to HR, and how HR ticks tasks off, is the platform's (X-06).

## Completion and hand-over to consumers
On the first confirmation (see `completion`) the three payloads and the HR task list are produced:
- `outputs/hr_employer.md`: address, first working day, source-tax status and reason, HR tasks and notes.
- `outputs/pension_fund.md`: the fund registration values HR enters in the portal (OQ-10).
- `outputs/zh_source_tax.md`: only if `source_tax_liable`; the exact calculator answers HR clicks through (D-16).

## Changes after submission (D-21)
- After the first submission, the employee can change **any** answer until the day before the first working day
  (that day included).
- A change uses the same form and the same logic: `ask_when`, `required_when`, `validation` and the derived
  values are re-evaluated; questions that become visible and required must be answered before the change can be
  confirmed; questions that become hidden lose their value (OQ-13). A change takes effect only when the employee
  confirms the form again.
- On every confirmed change, all payloads are recomputed and compared with the last confirmed version, consumer
  by consumer and target by target. For every consumer whose payload differs, HR gets one task
  "Update <consumer>" listing each changed target as `<target>: <old> → <new>`; a target that appears or
  disappears is shown with "(none)" on the missing side, and a whole payload that starts or stops applying (e.g.
  `zh_source_tax` when `source_tax_liable` changes) is listed target by target the same way. Values are shown as
  in the payload (dates `DD.MM.YYYY`).
  Example (Julia, S3:T-26, S3:T-28; her earlier date is assumed): first working day 01.03.2026 → 15.03.2026
  gives an HR-records update task with `HR:first_working_day: 01.03.2026 → 15.03.2026` and a pension-fund update
  task with `S2:P-01.insurance_start_date: 01.03.2026 → 01.04.2026`. The second task is exactly the update that
  was missed for Julia.
- "Update <consumer>" tasks are only ever **added** to the HR task list. A later confirmation never removes or
  replaces an earlier task, even one that is not ticked off yet: a lost update task is exactly the Julia error.
- From the first working day on, a **submitted** form is read-only for the employee. A first submission is always
  possible, also on or after the first working day. What happens to later changes, and whether HR may change
  answers itself, is open (OQ-06, interim: outside this product).

## Builder defaults (not product requirements; may be changed without a decision)
No source or decision states these. They are reasonable defaults so that the build is complete; change them
freely, but do not change anything in the sections above.
- **Navigation:** "Back" and "Next" on every step; "Next" checks the current step (required answers,
  `validation`) and shows the problems under the inputs. Error text for a missing answer: "Please answer this
  question."; for an impossible or badly formatted date: "Please enter a valid date in the format DD.MM.YYYY.".
  The final button reads "Confirm and submit"; it re-checks all visible steps and jumps to the first problem.
  After an answer change hides the current step, go to the next visible step.
- **Saving:** the platform saves the draft (D-20); default: save on every "Next".
- **Controls:** booleans as two radio buttons "Yes" / "No" without default; enums as radio buttons or a dropdown
  with the `label`s in the listed order; `country` as a searchable list of English country names (ISO 3166-1
  alpha-2), sorted alphabetically.
- **Children list:** buttons "Add a child" and "Remove"; entry heading "Child 1", "Child 2", ...; the explicit
  "none" answer is a tick-box "I have no such children", enabled only while the list is empty (adding a child
  unticks it); no maximum number of children.
- **Free text:** trim leading / trailing spaces; whitespace only counts as empty; maximum 100 characters.
- **Dates:** no range or plausibility checks beyond a real calendar date (the fund portal shows none, S2
  observation 21); in particular no rule that the date of birth is before the first working day.
- **Summary page:** answers grouped by step title, with the question labels; booleans as "Yes" / "No"; per-child
  answers under "Child 1", "Child 2", ...; derived values are not shown; an "Edit" link per step. The permit
  reminder is shown at the top of the page. After confirmation: "Thank you. Your answers have been sent to HR."
- **Re-opening after submission:** the employee sees the summary with an "Edit" link per step until the edit window
  closes, then the summary read-only.
- **HR tasks:** a task whose text is unchanged after a later confirmation keeps its ticked state; a new or changed
  task is shown as open.
- **Edit window:** measured against the `first_working_day` of the last confirmed version; time zone
  Europe/Zurich; the window closes at 23:59 on the day before the first working day.
- **Names of the update tasks (D-21):** "Update HR records" (`hr_employer`), "Update pension fund registration"
  (`pension_fund`), "Update Zurich source tax: re-run the calculator" (`zh_source_tax`).
- **Language:** employee texts in English; HR task texts in English; pension values in the portal's labels;
  calculator values in German.
