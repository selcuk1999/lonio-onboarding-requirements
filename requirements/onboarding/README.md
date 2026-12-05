# Onboarding requirements — start here

**Audience:** the engineering agents that build the employee onboarding form and its hand-over to HR, the
pension fund and the Zurich source-tax calculator. Everything needed to build it is in this folder; you should
not need to ask anyone. If something is unknown, it is in `open-questions.md` **with the behaviour to build now**.

## Purpose
A new employee of Muster AG answers every question once (S3:T-03). From the answers we produce:
- the **HR payload** (`outputs/hr_employer.md`): postal address, first working day, source-tax status and reason, and the HR task list;
- the **pension fund payload** for Pensionskasse Muster (`outputs/pension_fund.md`), in the portal's exact formats;
- for employees liable to source tax, the **exact answers for the Zurich source-tax calculator** (`outputs/zh_source_tax.md`): German question text and German option label per calculator question.

Each question is asked only of the people whose answer some consumer reads, and only as precisely as needed.

**Scope (D-20):** this package specifies the questionnaire and the data handed to each consumer. Invitation, login,
save / resume, the HR view and the delivery of the payloads are Lonio platform capabilities (out of scope, X-06);
the boundary is the section "Interface with the Lonio platform" in `process.md`.

## Reading order
1. `process.md` — steps, their order and visibility, the questionnaire logic, the interface with the Lonio platform
   (D-20), completion, changes after submission (D-21), and the **Builder defaults** (UX choices that are not
   product requirements and may be changed without a decision).
2. The index below, then the item files: `fields/` (questions, incl. per-child questions with `parent_list: children`),
   `derived/` (computed values, never asked), `notices/` (texts shown, nothing asked).
3. `outputs/` — what each consumer receives, value by value.
4. `decisions.md` (D-01..D-22, binding), `open-questions.md` (OQ-01..OQ-13, with interim behaviour),
   `out-of-scope.md` (X-01..X-06: do not build).
5. `scenarios.yaml` — acceptance tests: personas from the sources and edge cases, executable with
   `python3 pipeline/checks/run_checks.py onboarding`.

The format contract is `pipeline/templates/SPEC_FORMAT.md`.

## Conventions
- **Front matter is the truth.** Each item file has YAML front matter (machine-readable) and a Markdown body
  (What / When we ask / When it is required / Depends on / Who needs it / Edge cases). If they ever disagree,
  the front matter wins.
- **Expressions** (`ask_when`, `required_when`, `compute`, mapping `value` / `when`) use the small language of
  SPEC_FORMAT §3 and must be executed as written. A question that is not shown has the value `None`; derived
  values are `None` while the answers they need are missing, with one documented exception: `source_tax_liable` is
  `false` (not `None`) for a resident who has not yet answered the tax-status questions (see its file). Inside a
  `children` entry, names refer to that entry's fields first, then to top-level items.
- **Visibility:** a question is shown when its `ask_when` is true (re-evaluated on every change); when it becomes
  hidden its value is `None` and it is in no payload (its stored answer is discarded, OQ-13 interim).
  `required_when` is evaluated only for shown questions.
- **Types:** `boolean` = Yes / No; `enum` = the listed `options` (show `label`, store `value`); `country` =
  ISO 3166-1 alpha-2 code, shown as the country name; `date` = a real calendar date, entered and shown as
  `DD.MM.YYYY`, stored as ISO `YYYY-MM-DD`; `list` = repeatable group of the `item_fields`. Controls and error
  texts: `process.md`, Builder defaults.
- **Labels** are the exact English texts shown to the employee. Calculator values are exact German option labels,
  each mapping carries the verbatim German question text and all option labels (`question_de`, `options_de`);
  pension values are exact portal labels and `DD.MM.YYYY` dates.
- **Evidence:** `S1:<question>` / `S1:leaf:<n>` = Zurich calculator (`sources/S1-zh-calculator/`),
  `S2:P-0n[.field]` = pension portal screenshot (`sources/S2-pension-portal/screens.md`), `S3:T-nn` = HR meeting turn
  (`sources/S3-hr-meeting/turns.md`), `S1:node:<n>` = a crawled calculator state, `D-nn` = decision, `OQ-nn` =
  open question. End states (`S1:leaf:<n>`) are listed with their answers in `sources/S1-zh-calculator/leaves.md`.
- **Origin of this package:** written by the stage-4 `requirements-writer` from `work/02-model/` and
  `work/03-decisions/decisions.md`. The index tables below were generated from the item and process front matter;
  regenerate them (or update them by hand) whenever an item changes. Gates: `python3 pipeline/checks/lint.py onboarding`
  and `python3 pipeline/checks/run_checks.py onboarding --fuzz 2000`.

## Steps
| # | Step id | Title | Shown when | Purpose |
|---|---|---|---|---|
| 1 | `start` | Your start date | `true` | Confirms the first working day, HR's "number one thing" (S3:T-24); the pension insurance start is computed from it (D-11). Independent of everything else, so it comes first (D-17). |
| 2 | `personal` | About you | `true` | Name and date of birth, needed by the pension fund for everybody (S2:P-01) and by HR for post (S3:T-13, S3:T-14). |
| 3 | `address` | Your home address | `true` | The home address is the postal address for HR (S3:T-14) and decides where the employee lives (D-07), which decides who sees the tax-status questions and which cross-border questions apply (S3:T-48). The canton for the pension fund is asked here for residents of Switzerland (D-15). |
| 4 | `family` | Family | `true` | Civil status for everybody (pension fund, S2:P-01.civil_status) and the spouse's date of birth (S2:P-05). Must come before the tax-status step because the spouse exception and the calculator branch depend on it (D-17). |
| 5 | `tax_status` | Citizenship and permit | `lives_in_switzerland` | Decides whether the employee must answer the source-tax questions (`source_tax_liable`) before any of them is shown (S3:T-08; D-03). Skipped entirely for people living abroad, who are always liable (D-01, D-04). |
| 6 | `source_tax` | Source tax | `source_tax_liable` | The answers the Zurich calculator needs (S3:T-12), only for liable employees (D-03): church, spouse's income, children, cross-border questions. |
| 7 | `finish` | Summary and confirmation | `true` | Summary of all answers, the permit reminder (D-18, S3:T-42) on this final page, and the confirmation that submits the form. |

## Index of questions and notices (in form order)
| Step | Order | Id | Kind | Type | Label | Asked when (`ask_when`) | Required when | Used by |
|---|---|---|---|---|---|---|---|---|
| `start` | 10 | [`first_working_day`](fields/first_working_day.md) | question | date | What is your first working day? | `true` | `true` | hr_employer, insurance_start_date |
| `personal` | 10 | [`first_name`](fields/first_name.md) | question | string | First name | `true` | `true` | pension_fund, hr_employer |
| `personal` | 20 | [`last_name`](fields/last_name.md) | question | string | Last name | `true` | `true` | pension_fund, hr_employer |
| `personal` | 30 | [`date_of_birth`](fields/date_of_birth.md) | question | date | Date of birth | `true` | `true` | pension_fund |
| `address` | 10 | [`address_street`](fields/address_street.md) | question | string | Street | `true` | `true` | hr_employer |
| `address` | 20 | [`address_house_number`](fields/address_house_number.md) | question | string | House number | `true` | `true` | hr_employer |
| `address` | 30 | [`address_postcode`](fields/address_postcode.md) | question | string | Postcode | `true` | `true` | hr_employer |
| `address` | 40 | [`address_town`](fields/address_town.md) | question | string | Town | `true` | `true` | hr_employer |
| `address` | 50 | [`address_country`](fields/address_country.md) | question | country | Country | `true` | `true` | hr_employer, lives_in_switzerland, residence_country_group |
| `address` | 60 | [`canton`](fields/canton.md) | question | enum | In which canton do you live? | `lives_in_switzerland` | `true` | pension_fund |
| `family` | 10 | [`civil_status`](fields/civil_status.md) | question | enum | What is your civil status? | `true` | `true` | pension_civil_status, tax_civil_status, spouse_date_of_birth, spouse_lives_in_switzerland, spouse_has_income, hr_employer, pension_fund |
| `family` | 20 | [`spouse_date_of_birth`](fields/spouse_date_of_birth.md) | question | date | Date of birth of your spouse or registered partner | `civil_status in ('married', 'registered_partnership')` | `true` | pension_fund, hr_employer |
| `tax_status` | 10 | [`is_swiss`](fields/is_swiss.md) | question | boolean | Do you have Swiss citizenship? | `lives_in_switzerland` | `true` | source_tax_liable, has_c_permit, bring_permit_reminder, hr_employer, spouse_lives_in_switzerland |
| `tax_status` | 20 | [`has_c_permit`](fields/has_c_permit.md) | question | boolean | Do you have a C permit? | `lives_in_switzerland and is_swiss == False` | `true` | source_tax_liable, spouse_lives_in_switzerland, hr_employer |
| `tax_status` | 30 | [`spouse_lives_in_switzerland`](fields/spouse_lives_in_switzerland.md) | question | boolean | Does your spouse or registered partner live in Switzerland? | `lives_in_switzerland and is_swiss == False and has_c_permit == False and civil_status in ('married', 'registered_partnership')` | `true` | source_tax_liable, spouse_is_swiss, hr_employer, spouse_has_c_permit |
| `tax_status` | 40 | [`spouse_is_swiss`](fields/spouse_is_swiss.md) | question | boolean | Does your spouse or registered partner have Swiss citizenship? | `spouse_lives_in_switzerland == True` | `true` | source_tax_liable, spouse_has_c_permit, hr_employer |
| `tax_status` | 50 | [`spouse_has_c_permit`](fields/spouse_has_c_permit.md) | question | boolean | Does your spouse or registered partner have a C permit? | `spouse_lives_in_switzerland == True and spouse_is_swiss == False` | `true` | source_tax_liable, hr_employer |
| `source_tax` | 10 | [`church_member`](fields/church_member.md) | question | boolean | Are you a member of the Roman Catholic, Christian Catholic or Evangelical Reformed church? | `source_tax_liable` | `true` | zh_source_tax |
| `source_tax` | 20 | [`spouse_has_income`](fields/spouse_has_income.md) | question | boolean | Does your spouse or registered partner have a job or receive replacement income? | `source_tax_liable and civil_status in ('married', 'registered_partnership')` | `true` | zh_source_tax |
| `source_tax` | 30 | [`children`](fields/children.md) | question | list | Your children who are minors, or of age and in their first education | `source_tax_liable` | `true` | zh_source_tax, has_children |
| `source_tax` | 31 | [`child_group`](fields/child_group.md) | question | enum | Is this child a minor, or of age and in their first education? | `true` | `true` | zh_source_tax, child_alternating_care, child_common_household_other_parent, child_custody_type, child_has_custody, child_mainly_supported, child_shared_custody |
| `source_tax` | 32 | [`child_in_same_household`](fields/child_in_same_household.md) | question | boolean | Does this child live in your household? | `true` | `true` | zh_source_tax, child_common_household_other_parent, child_custody_type, child_has_custody, child_mainly_supported, child_shared_custody |
| `source_tax` | 33 | [`child_custody_type`](fields/child_custody_type.md) | question | enum | Do you share parental custody of this child, or do you have sole custody? | `child_group == 'minor' and child_in_same_household == True` | `true` | zh_source_tax, child_alternating_care, child_common_household_other_parent |
| `source_tax` | 34 | [`child_has_custody`](fields/child_has_custody.md) | question | boolean | Do you have parental custody of this child? | `child_group == 'minor' and child_in_same_household == False and tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet'` | `true` | zh_source_tax, child_alternating_care |
| `source_tax` | 35 | [`child_shared_custody`](fields/child_shared_custody.md) | question | boolean | Do you share parental custody of this child? | `child_group == 'minor' and child_in_same_household == False and tax_civil_status == 'Verheiratet oder eingetragene Partnerschaft'` | `true` | zh_source_tax, child_alternating_care |
| `source_tax` | 36 | [`child_common_household_other_parent`](fields/child_common_household_other_parent.md) | question | boolean | Do you live in the same household as this child's other parent? | `child_in_same_household == True and (child_group == 'adult_in_first_education' or child_custody_type == 'shared')` | `true` | zh_source_tax, child_alternating_care, child_main_financial_contributor, child_mainly_supported |
| `source_tax` | 37 | [`child_alternating_care`](fields/child_alternating_care.md) | question | boolean | Do you and the other parent take turns looking after this child (alternating care)? | `child_group == 'minor' and ((child_custody_type == 'shared' and child_common_household_other_parent == False) or child_shared_custody == True or child_has_custody == True)` | `true` | zh_source_tax, child_main_financial_contributor |
| `source_tax` | 38 | [`child_main_financial_contributor`](fields/child_main_financial_contributor.md) | question | enum | Who contributes more to this child's maintenance? | `child_alternating_care == True or (child_common_household_other_parent == True and tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet')` | `true` | zh_source_tax |
| `source_tax` | 39 | [`child_mainly_supported`](fields/child_mainly_supported.md) | question | boolean | Do you pay more than half of this child's maintenance? | `child_group == 'adult_in_first_education' and (child_in_same_household == False or child_common_household_other_parent == False)` | `true` | zh_source_tax |
| `source_tax` | 40 | [`daily_return_germany`](fields/daily_return_germany.md) | question | boolean | Do you return to your home in Germany every day after work? | `source_tax_liable and residence_country_group == 'DE'` | `true` | zh_source_tax, daily_return_reasonable, residence_certificate_provided |
| `source_tax` | 41 | [`residence_certificate_provided`](fields/residence_certificate_provided.md) | question | boolean | Have you already provided a certificate of residence (Ansässigkeitsbescheinigung)? | `source_tax_liable and residence_country_group == 'DE' and daily_return_germany == True` | `true` | zh_source_tax, hr_employer |
| `source_tax` | 42 | [`daily_return_reasonable`](fields/daily_return_reasonable.md) | question | boolean | Is your home less than 100 km away by road, so that going home every day would in principle be reasonable? | `source_tax_liable and residence_country_group == 'DE' and daily_return_germany == False` | `true` | zh_source_tax, proof_non_return_days_over_60 |
| `source_tax` | 43 | [`proof_non_return_days_over_60`](fields/proof_non_return_days_over_60.md) | question | boolean | Have you already provided proof of more than 60 work-related days this calendar year on which you did not return home? | `source_tax_liable and residence_country_group == 'DE' and daily_return_reasonable == True` | `true` | zh_source_tax, hr_employer |
| `source_tax` | 50 | [`daily_return_liechtenstein`](fields/daily_return_liechtenstein.md) | question | boolean | Do you return to your home in Liechtenstein every day after work? | `source_tax_liable and residence_country_group == 'LI'` | `true` | zh_source_tax, non_return_days_over_45 |
| `source_tax` | 51 | [`non_return_days_over_45`](fields/non_return_days_over_45.md) | question | boolean | Will you have more than 45 work-related days this calendar year on which you do not return home? | `source_tax_liable and residence_country_group == 'LI' and daily_return_liechtenstein == False` | `true` | zh_source_tax, hr_employer |
| `finish` | 10 | [`bring_permit_reminder`](notices/bring_permit_reminder.md) | notice |  | If you hold a Swiss residence or work permit, please bring it on your first working day. | `lives_in_switzerland == False or is_swiss == False` | `` | hr_employer |

## Index of derived values (never asked)
| Id | Type | Compute | Used by |
|---|---|---|---|
| [`has_children`](derived/has_children.md) | boolean | `None if children == None else len(children) > 0` | zh_source_tax |
| [`insurance_start_date`](derived/insurance_start_date.md) | date | `first_working_day if day(first_working_day) == 1 else first_day_of_next_month(first_working_day)` | pension_fund |
| [`lives_in_switzerland`](derived/lives_in_switzerland.md) | boolean | `None if address_country == None else address_country == 'CH'` | zh_source_tax, hr_employer, pension_fund, source_tax_liable, is_swiss, canton, bring_permit_reminder, has_c_permit, spouse_lives_in_switzerland |
| [`pension_civil_status`](derived/pension_civil_status.md) | enum | `{'single': 'Single', 'married': 'Married', 'divorced': 'Divorced', 'widowed': 'Widowed', 'registered_partnership': None, 'separated': None}[civil_status]` | pension_fund |
| [`residence_country_group`](derived/residence_country_group.md) | enum | `None if address_country in (None, 'CH') else ('DE' if address_country == 'DE' else ('LI' if address_country == 'LI' else 'other'))` | zh_source_tax, daily_return_germany, daily_return_liechtenstein, residence_certificate_provided, hr_employer, daily_return_reasonable, non_return_days_over_45, proof_non_return_days_over_60 |
| [`source_tax_liable`](derived/source_tax_liable.md) | boolean | `None if lives_in_switzerland == None else ((not lives_in_switzerland) or (is_swiss == False and has_c_permit == False and not (spouse_lives_in_switzerland == True and (spouse_is_swiss == True or spouse_has_c_permit == True))))` | zh_source_tax, hr_employer, church_member, spouse_has_income, children, daily_return_germany, daily_return_liechtenstein, daily_return_reasonable, non_return_days_over_45, proof_non_return_days_over_60, residence_certificate_provided |
| [`tax_civil_status`](derived/tax_civil_status.md) | enum | `None if civil_status == None else ('Verheiratet oder eingetragene Partnerschaft' if civil_status in ('married', 'registered_partnership') else 'Ledig, Geschieden, Getrennt, Verwitwet')` | zh_source_tax, child_has_custody, child_shared_custody, child_main_financial_contributor |
| [`tax_income_type`](derived/tax_income_type.md) | string | `'Erwerbseinkommen'` | zh_source_tax |

## Outputs
| File | Consumer | Applies when | Hand-over (D-20: payload to the platform on every confirmation) |
|---|---|---|---|
| [`outputs/hr_employer.md`](outputs/hr_employer.md) | HR at Muster AG | always | HR payload + HR task list (incl. "Update <consumer>" tasks after changes, D-21) |
| [`outputs/pension_fund.md`](outputs/pension_fund.md) | Pensionskasse Muster employer portal | always | portal values in portal order; HR types them into the portal (OQ-10) |
| [`outputs/zh_source_tax.md`](outputs/zh_source_tax.md) | Zurich source-tax calculator, operated by HR | `source_tax_liable` | per calculator question: German question text and German option label HR clicks (D-16) |

## Notes for builders
- `has_children` and `zh_tariff_code`: D-14 and D-16 mention them. `has_children` is a derived value (at least one entry in
  `children`); `zh_tariff_code` is **not built** (D-16 option A: HR runs the calculator).
- Nothing in `open-questions.md` blocks the build or the employee: every gap has a buildable interim behaviour,
  usually an HR task in `outputs/hr_employer.md`.
- Everything in `process.md` "Builder defaults" is a default, not a requirement: no source or decision states it.
