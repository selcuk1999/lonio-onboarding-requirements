# Privacy review — onboarding (stage 5, round 2)

Reviewer: `privacy-reviewer`. Scope: every question in `requirements/onboarding/` (35 questions in `fields/`,
including the 9 per-child questions with `parent_list: children`). The notice and the derived values collect
nothing and are listed after the table. Consumer needs were checked only against the sources
`sources/S1-zh-calculator/questions.md`, `sources/S2-pension-portal/screens.md` and
`sources/S3-hr-meeting/turns.md`. Round 1 is archived in `reports/round-1/privacy-review.md`.

Method per question: (1) which consumer field reads it (output mapping, or a derived value / gate that a consumer
reads), (2) the `ask_when` audience compared with the audience for which that consumer actually needs it,
(3) the stored granularity compared with the finest distinction any consumer makes, (4) special-category data.
An over-ask that the human explicitly accepted in a decision is reported as `OK (accepted exception, D-xx)`.

Changes since round 1
- `spouse_date_of_birth` for registered partners: the human took D-22 (option A, "keep asking provisionally,
  documented as a known exception until the fund answers"). The item now carries the "Accepted exception (D-22)"
  paragraph with the narrowing to apply if the fund does not need it; OQ-03 records it. Verdict now
  `OK (accepted exception, D-22)`.
- `civil_status`: the round-1 advisory (registered partnership can reveal sensitive information, add a help text
  saying why it is asked) is addressed: the help text now names both consumers and why registered partnership and
  separated are listed separately.
- D-20 / D-21 add platform inputs (employee e-mail, planned first working day) and edits after submission. The
  e-mail is not a question and is in no payload (`process.md`, Interface); the planned date only pre-fills
  `first_working_day`. Hidden answers are discarded (OQ-13 interim), also after edits (D-21). No new data collected.

General observations
- The calculator shows `civilStatus`, `religiousAffiliation`, `withChildren` (and `partnerEmployed` for the married
  group) whenever `incomeType` = "Erwerbseinkommen", independent of residence (S1:civilStatus,
  S1:religiousAffiliation, S1:withChildren, S1:partnerEmployed "Shown when"). So HR cannot reach any result,
  including "Grundsätzlich keine Quellensteuerpflicht" for Liechtenstein daily returners, without them; asking
  them of every liable employee is justified (D-02 A, D-03 A).
- Every per-child `ask_when` was compared with the "Shown when" conditions in S1 `questions.md`; all nine match
  the calculator exactly (no extra branch, no missing branch). No child name or date of birth is collected.

## Questions

| question | consumer(s) that read it | asked to whom | verdict | suggestion |
|---|---|---|---|---|
| `first_working_day` | HR (`HR:first_working_day`, S3:T-24); pension via `insurance_start_date` (S2:P-01.insurance_start_date, S3:T-26, S3:T-28) | everyone | OK | — |
| `first_name` | pension (S2:P-01.first_name, required S2:P-06.first_name); HR post (S3:T-14) | everyone | OK | — |
| `last_name` | pension (S2:P-01.last_name, required S2:P-06.last_name); HR post (S3:T-14) | everyone | OK | — |
| `date_of_birth` | pension (S2:P-01.date_of_birth, `DD.MM.YYYY`, required S2:P-06.date_of_birth) | everyone | OK | Full date is the portal's format; HR and calculator do not read it, as the item states. |
| `address_street` | HR post (S3:T-14, S3:T-16) | everyone | OK | — |
| `address_house_number` | HR post (S3:T-14) | everyone | OK | — |
| `address_postcode` | HR post (S3:T-14) | everyone | OK | — |
| `address_town` | HR post (S3:T-14) | everyone | OK | — |
| `address_country` | HR post (S3:T-14); calculator via `lives_in_switzerland` (S1:centerOfLife__residenceInSwitzerland) and `residence_country_group` (S1:centerOfLife__country: Deutschland / Liechtenstein / Anderes Land); liability rule (S3:T-48) | everyone | OK | Country is part of the postal address anyway; residence is derived instead of asked (D-07). |
| `canton` | pension (S2:P-01.canton, 26 options S2:P-02.canton, required S2:P-06.canton) | residents of Switzerland | OK | Interim (OQ-02): if the fund answers "workplace canton", the question becomes NOT NEEDED and must be removed (D-15 already says so). |
| `civil_status` | pension via `pension_civil_status` (S2:P-03.civil_status: 4 options, required S2:P-06.civil_status); calculator via `tax_civil_status` (S1:civilStatus: 2 groups); HR task for registered partnership / separated; gates spouse questions | everyone | OK | 6 values is the coarsest list that maps to both consumers without guessing (D-08). Help text now explains why registered partnership / separated are listed (round-1 advisory done). |
| `spouse_date_of_birth` | pension (S2:P-05.spouse_s_date_of_birth, required S2:P-07) for Married; for registered partners only `HR:partner_date_of_birth` | married and registered partnership | OK (accepted exception, D-22) | Over-ask for registered partners (portal shows the field only for Married, S2 obs. 7; Anna does not know if the fund wants partner details, S3:T-36), explicitly accepted by the human in D-22 until the fund answers OQ-03. When it does and says no: narrow `ask_when` to `civil_status == 'married'` and drop `HR:partner_date_of_birth` (as the item states). |
| `is_swiss` | liability rule (S3:T-10, S3:T-48) → `source_tax_liable`, `HR:source_tax_reason`; permit reminder gate | residents of Switzerland | OK | Boolean instead of nationality (D-04); not asked abroad, where "it doesn't matter what passport you have" (S3:T-48). |
| `has_c_permit` | liability rule (S3:T-38) → `source_tax_liable`, `HR:source_tax_reason` | non-Swiss residents of Switzerland | OK | Boolean instead of permit type (D-05). |
| `spouse_lives_in_switzerland` | liability rule (S3:T-44, S3:T-46) → `source_tax_liable`, `HR:source_tax_reason` | non-Swiss residents without C permit, married / partnered | OK | Asked first; "No" ends the spouse check (D-06). Registered partners included by D-10. |
| `spouse_is_swiss` | liability rule (S3:T-44) | as above, and spouse lives in Switzerland | OK | Boolean instead of the spouse's nationality Anna mentions (S3:T-46) (D-06). |
| `spouse_has_c_permit` | liability rule (S3:T-44) | as above, and spouse not Swiss | OK | Boolean instead of permit type (D-06). |
| `church_member` | calculator (S1:religiousAffiliation: "röm.-kath., christ.-kath., evang.-ref." vs "Keine oder andere") | liable employees only | SENSITIVE | Religion is special-category data. Check passed: only liable employees (calculator shows it on every Erwerbseinkommen path), one yes/no matching the calculator's two options exactly (D-13), and the help text explains why and what is not asked ("Your answer sets your source-tax tariff. We do not ask which church or religion."). No change needed. |
| `spouse_has_income` | calculator (S1:partnerEmployed) | liable employees, married / partnered | OK | Matches calculator condition `civilStatus` = "Verheiratet oder eingetragene Partnerschaft". |
| `children` (list) | calculator (S1:withChildren via `has_children`; one `child-N` block per entry) | liable employees only | OK | Only qualifying children (D-14); no names or birth dates. |
| `child_group` | calculator (S1:child-N__childGroup) | every listed child | OK | Two options instead of age / birth date. |
| `child_in_same_household` | calculator (S1:child-N__childInSameHousehold) | every listed child | OK | Calculator asks it for both groups. |
| `child_custody_type` | calculator (S1:child-N__parentalCareCustody) | minor child in the household | OK | Matches calculator condition. |
| `child_has_custody` | calculator (S1:child-N__parentalCare) | minor child outside the household, group "Ledig, …" | OK | Matches calculator condition. |
| `child_shared_custody` | calculator (S1:child-N__custody) | minor child outside the household, married / partnered | OK | Matches calculator condition. |
| `child_common_household_other_parent` | calculator (S1:child-N__household) | child in the household and (adult in first education, or minor with shared custody) | OK | Matches both calculator conditions. |
| `child_alternating_care` | calculator (S1:child-N__alternatingCustody) | minor child, in the three calculator branches | OK | Matches all three calculator conditions. |
| `child_main_financial_contributor` | calculator (S1:child-N__mainFinancialContributor) | alternating care, or common household with other parent and group "Ledig, …" | OK | Matches all five calculator conditions; married employees living with the other parent are correctly not asked. Two options, no amounts. |
| `child_mainly_supported` | calculator (S1:child-N__financiallySupported) | adult child in first education, outside the household or parents not living together | OK | Matches both calculator conditions; yes/no ">50 %", no amounts. |
| `daily_return_germany` | calculator (S1:centerOfLife__dailyReturnToGermany) | liable residents of Germany | OK | — |
| `residence_certificate_provided` | calculator (S1:centerOfLife__gre1_gre2); HR follow-up task (D-19) | Germany, daily return | OK | — |
| `daily_return_reasonable` | calculator (S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable) | Germany, no daily return | OK | Yes/no instead of workplace address or distance. |
| `proof_non_return_days_over_60` | calculator (S1:centerOfLife__gre3); HR follow-up task (D-19) | Germany, no daily return, return reasonable | OK | Yes/no instead of a day count. |
| `daily_return_liechtenstein` | calculator (S1:centerOfLife__dailyReturnToLiechtenstein) | liable residents of Liechtenstein | OK | — |
| `non_return_days_over_45` | calculator (S1:centerOfLife__moreThanFortyFiveNonReturnDays); HR follow-up task (D-19) | Liechtenstein, no daily return | OK | Yes/no instead of a day count. |

Not questions (nothing collected), checked for completeness:
- `bring_permit_reminder` (notice): shows text only; deliberately no permit-type question to target it (D-05, D-18).
- Derived values `lives_in_switzerland`, `residence_country_group`, `source_tax_liable`, `tax_civil_status`,
  `pension_civil_status`, `insurance_start_date`, `has_children`, `tax_income_type`: computed instead of asked;
  each is read by a consumer or a gate.
- Platform inputs (D-20): employee e-mail (platform only, in no payload) and planned first working day (pre-fill
  only). Neither is a question.
- Out of scope X-01 (photo) and X-05 (AHV): not collected.

## Under-asked consumer inputs

Consumer inputs that our questions cannot fill for some people (unchanged from round 1):

1. **Pension "Canton" for employees living abroad** (S2:P-01.canton, required S2:P-06.canton; Stefan in
   Konstanz, Liechtenstein employee, S3:T-48). Not asked abroad; HR task `HR:task_pension_canton` (OQ-01). If the
   fund means the workplace canton, HR fills it (D-15) and nothing more must be asked.
2. **Pension "Civil status" for registered partnership and separated** (S2:P-03.civil_status: only Single /
   Married / Divorced / Widowed; required S2:P-06.civil_status). Not fillable by asking more; HR task
   `HR:task_pension_civil_status` (OQ-03, OQ-04).
3. **Pension "Spouse's date of birth" for separated employees**, if the fund says separated = Married
   (S2:P-05 / S2:P-07 require it for Married). Not asked of separated people (OQ-04); HR would have to chase it.
4. **Pension "Spouse's date of birth" for divorced / widowed**, if the portal shows the field for them (not shown
   in any screenshot, S2 observation 9; OQ-05, low risk). Not asked today.
5. **Registered partner's "details" beyond the date of birth** (S3:T-36: "if they want the partner's details
   too"). Only the date of birth is collected provisionally (D-09, D-22); anything else is not asked (OQ-03).

No under-asked input for the Zurich calculator: all 22 calculator questions are filled for every liable employee
(constant, derived or asked; `not_mapped: []`); non-qualifying children are omitted by design (D-14). For HR, the
spouse's nationality and permit Anna mentions (S3:T-46) are deliberately reduced to booleans (D-06); HR's actual
need, the liability check, is served by `HR:source_tax_liable` / `HR:source_tax_reason`.

## Counts per verdict

| Verdict | Count | Items |
|---|---|---|
| OK | 34 | all others, incl. `spouse_date_of_birth` as accepted exception (D-22) |
| OVER-ASKED | 0 | — |
| TOO FINE | 0 | — |
| NOT NEEDED | 0 | — |
| SENSITIVE | 1 | `church_member` (minimal and explained; no change needed) |
| **Total questions** | **35** | |

Accepted exceptions: 1 (`spouse_date_of_birth` for registered partners, D-22, tied to OQ-03).
Under-asked consumer inputs: 5 (all pension fund; all covered by OQ-01, OQ-03, OQ-04, OQ-05).

Gate (CLAUDE.md: 0 OVER-ASKED / NOT NEEDED): **green**.
