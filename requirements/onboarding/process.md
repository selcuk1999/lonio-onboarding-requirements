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
    purpose: "Summary of all answers, the permit reminder (D-18, S3:T-42) next to the first working day, and the confirmation that submits the form."
completion: "The employee has answered every question that is shown and required (for `children`: added at least one child or ticked 'I have no such children'), has seen the summary and has clicked 'Confirm and submit'. Then the HR summary, the fund registration sheet and (if liable) the calculator answers are produced."
---

## Purpose
The onboarding form asks a new employee of Muster AG for everything HR, the pension fund (Pensionskasse Muster)
and the Zurich source-tax calculator need, once (S3:T-03). Every question is asked only of the people whose answer
a consumer reads, and only in the granularity the consumer needs. The employee fills it in; HR receives the
results described in `outputs/`.

## Steps
The order is decided (D-17): each step only needs answers from earlier steps.

1. **start** — `first_working_day`. HR may have pre-filled a planned date; the employee confirms or corrects it (D-11).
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
7. **finish** — read-only summary of all answers, the notice `bring_permit_reminder` (if shown), and the button
   "Confirm and submit".

Inside a step, questions are shown in `order`. A question appears as soon as its `ask_when` becomes true and
disappears as soon as it becomes false (re-evaluated on every answer change). A step whose `show_when` is false,
or that has no visible question or notice, is skipped in navigation.

## Navigation and saving
- Buttons "Back" and "Next" on every step; "Next" validates the current step: every visible question whose
  `required_when` is true must be answered (error text under the input: "Please answer this question."), and every
  `validation` rule must hold (its `message` is shown under the input).
- Dates are entered and displayed as `DD.MM.YYYY` and stored as ISO `YYYY-MM-DD`. A date that does not exist
  (e.g. 31.02.2026) is rejected with "Please enter a valid date in the format DD.MM.YYYY.".
- Answers are saved on every "Next", so the employee can leave and come back.
- When a question becomes hidden because an earlier answer changed, its stored answer is deleted (we keep no data
  that is not needed). For a list entry, hidden per-child questions are deleted the same way.
- Booleans are shown as two radio buttons "Yes" / "No" with no default. Enums are shown with their `label`s, in
  the listed order; `country` is a searchable list of country names stored as ISO 3166 alpha-2 codes.

## Completion and hand-over to consumers
On "Confirm and submit" (see `completion`):
- `outputs/hr_employer.md`: HR summary with address, first working day, source-tax status and reason, and the open
  HR tasks.
- `outputs/pension_fund.md`: fund registration sheet, entered by HR in the portal (OQ-10).
- `outputs/zh_source_tax.md`: only if `source_tax_liable`; the exact calculator answers HR clicks through (D-16).

## Changes after submission
Interim behaviour from OQ-06: until the first working day, the employee and HR can still change
`first_working_day`. Every change recomputes `insurance_start_date`; if it changes, HR gets the task
"Update the pension fund registration: insurance start <old> → <new>" (dates `DD.MM.YYYY`). Other answers are
changed by HR on the employee's request; any change regenerates the outputs and, if a calculator answer changed,
creates the HR task "Re-run the Zurich source-tax calculator". A general change-of-data process is a later process.
