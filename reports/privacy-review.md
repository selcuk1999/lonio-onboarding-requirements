# Privacy review — onboarding (stage 5)

Reviewer: `privacy-reviewer`. Scope: every question in `requirements/onboarding/` (35 questions in `fields/`,
including the 9 per-child questions; the notice and the derived values collect nothing and are listed at the end).
Consumer needs were checked against the sources: `sources/S1-zh-calculator/questions.md` (plus `tree.md` /
`outcomes.md` for the question order and results), `sources/S2-pension-portal/screens.md` and
`sources/S3-hr-meeting/turns.md`.

Method per question: (1) which consumer field reads it (output mapping, or a derived value / gate that a consumer
reads), (2) the `ask_when` audience compared with the audience for which that consumer actually needs it,
(3) the stored granularity compared with the finest distinction any consumer makes, (4) special-category data.

General observations
- The calculator (S1) asks `civilStatus`, `religiousAffiliation`, `partnerEmployed`, `withChildren` and the child
  block **before** the `centerOfLife__*` questions on every Erwerbseinkommen path (S1 tree). So even for liable
  people whose result is "Grundsätzlich keine Quellensteuerpflicht" (Liechtenstein daily returners), HR cannot reach
  a result without these answers: asking them of every liable employee is justified.
- Every per-child `ask_when` was compared with the "Shown when" conditions of S1 `questions.md`: all nine match the
  calculator exactly (no extra branch, no missing branch). No child name or date of birth is collected.
- Hidden answers are deleted when a question becomes hidden (`process.md`), so no stale data is kept.

## Questions

| question | consumer(s) that read it | asked to whom | verdict | suggestion |
|---|---|---|---|---|
| `first_working_day` | HR (`HR:first_working_day`, S3:T-24); pension via `insurance_start_date` (S2:P-01.insurance_start_date, S3:T-26/T-28) | everyone | OK | — |
| `first_name` | pension (S2:P-01.first_name, required S2:P-06); HR post (S3:T-14) | everyone | OK | — |
| `last_name` | pension (S2:P-01.last_name, required S2:P-06); HR post (S3:T-14) | everyone | OK | — |
| `date_of_birth` | pension (S2:P-01.date_of_birth, required S2:P-06, `DD.MM.YYYY`) | everyone | OK | Full date is the portal format; HR and calculator do not read it, which the item states. |
| `address_street` | HR post (S3:T-14, S3:T-16) | everyone | OK | — |
| `address_house_number` | HR post (S3:T-14) | everyone | OK | — |
| `address_postcode` | HR post (S3:T-14) | everyone | OK | — |
| `address_town` | HR post (S3:T-14) | everyone | OK | — |
| `address_country` | HR post (S3:T-14); calculator via `lives_in_switzerland` (S1:centerOfLife__residenceInSwitzerland) and `residence_country_group` (S1:centerOfLife__country); liability rule (S3:T-48) | everyone | OK | Country is part of the postal address anyway; residence is derived from it instead of asked (D-07). |
| `canton` | pension (S2:P-01.canton, 26 options S2:P-02, required S2:P-06) | residents of Switzerland | OK | Interim, tied to OQ-02: if the fund answers "workplace canton", this question becomes NOT NEEDED and must be removed (D-15 already says so). |
| `civil_status` | pension via `pension_civil_status` (S2:P-03: 4 options); calculator via `tax_civil_status` (S1:civilStatus: 2 groups); HR task for registered partnership / separated; gates spouse questions | everyone | OK | 6 values is the coarsest list that maps to both consumers without guessing (D-08): separated must not collapse into "Married" (calculator puts it in the Ledig group), registered partnership has no portal option. Advisory: "In a registered partnership" may indirectly reveal sensitive personal information; it is needed (no portal option → HR task, OQ-03), so keep it, but consider a help text saying why it is asked. |
| `spouse_date_of_birth` | pension (S2:P-05.spouse_s_date_of_birth) **only for Married** (`when: civil_status == 'married'`); for registered partners only `HR:partner_date_of_birth`, "for the fund if it asks" | married **and registered partnership** | OVER-ASKED | No source consumer needs it for registered partners: the portal shows the field only for Married (S2:P-05, S2:P-07, obs. 7–8) and Anna does not know whether the fund wants "the partner's details" (S3:T-36). Narrower condition: `civil_status == 'married'`. This audience was chosen deliberately by the human (D-09, "until the fund answers", OQ-03), so this is a **product call, not a writer fix**: the human either confirms D-09 as an accepted exception, or narrows the condition until the fund confirms it wants the partner's date of birth. |
| `is_swiss` | liability rule (S3:T-10, S3:T-48) → `source_tax_liable`, `HR:source_tax_reason`; permit reminder | residents of Switzerland | OK | Boolean instead of nationality (D-04); not asked abroad, where "it doesn't matter what passport you have" (S3:T-48). |
| `has_c_permit` | liability rule (S3:T-38) → `source_tax_liable`, `HR:source_tax_reason` | non-Swiss residents of Switzerland | OK | Boolean instead of permit type (D-05): only the C permit changes the rule. |
| `spouse_lives_in_switzerland` | liability rule (S3:T-44, S3:T-46) → `source_tax_liable`, `HR:source_tax_reason` | non-Swiss residents without C permit who are married / partnered | OK | Asked first; "No" ends the spouse check (D-06). Registered partners included by D-10. |
| `spouse_is_swiss` | liability rule (S3:T-44) | as above, and spouse lives in Switzerland | OK | Boolean instead of the spouse's nationality that Anna mentions (S3:T-46); the rule only needs Swiss yes/no (D-06). |
| `spouse_has_c_permit` | liability rule (S3:T-44) | as above, and spouse not Swiss | OK | Boolean instead of permit type (D-06). |
| `church_member` | calculator (S1:religiousAffiliation: only "röm.-kath., christ.-kath., evang.-ref." vs "Keine oder andere") | liable employees only | SENSITIVE | Religion is special-category data. Check passed: asked only of liable employees (the calculator needs it on every path before the result, S1 tree), as one yes/no that matches the calculator's two options exactly (D-13), and the help text explains why and what is not asked ("Your answer sets your source-tax tariff. We do not ask which church or religion."). No change needed. |
| `spouse_has_income` | calculator (S1:partnerEmployed) | liable employees who are married / partnered | OK | Matches the calculator condition `civilStatus` = "Verheiratet oder eingetragene Partnerschaft". |
| `children` (list) | calculator (S1:withChildren via `has_children`, one `child-N` block per entry) | liable employees only | OK | Only qualifying children are collected (D-14; "weder noch" gives the same result as no child, S1:leaf:63); no names or birth dates. |
| `child_group` | calculator (S1:child-N__childGroup) | every listed child | OK | Two options instead of age / birth date. |
| `child_in_same_household` | calculator (S1:child-N__childInSameHousehold) | every listed child | OK | Calculator asks it for both age groups. |
| `child_custody_type` | calculator (S1:child-N__parentalCareCustody) | minor child in the household | OK | Matches calculator condition. |
| `child_has_custody` | calculator (S1:child-N__parentalCare) | minor child outside the household, employee in group "Ledig, …" | OK | Matches calculator condition. |
| `child_shared_custody` | calculator (S1:child-N__custody) | minor child outside the household, employee married / partnered | OK | Matches calculator condition. |
| `child_common_household_other_parent` | calculator (S1:child-N__household) | child in the household and (adult in first education, or minor with shared custody) | OK | Matches both calculator conditions. |
| `child_alternating_care` | calculator (S1:child-N__alternatingCustody) | minor child, in the three calculator branches | OK | Matches all three calculator conditions. |
| `child_main_financial_contributor` | calculator (S1:child-N__mainFinancialContributor) | alternating care, or common household with other parent and group "Ledig, …" | OK | Matches all five calculator conditions; married employees living with the other parent are correctly not asked. Two options, no amounts. |
| `child_mainly_supported` | calculator (S1:child-N__financiallySupported) | adult child in first education, outside the household or parents not living together | OK | Matches both calculator conditions; yes/no ">50 %", no amounts. |
| `daily_return_germany` | calculator (S1:centerOfLife__dailyReturnToGermany) | liable residents of Germany | OK | — |
| `residence_certificate_provided` | calculator (S1:centerOfLife__gre1_gre2); HR follow-up task (D-19) | Germany, daily return | OK | — |
| `daily_return_reasonable` | calculator (S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable) | Germany, no daily return | OK | Yes/no instead of an address of the workplace or a distance. |
| `proof_non_return_days_over_60` | calculator (S1:centerOfLife__gre3); HR follow-up task (D-19) | Germany, no daily return, return reasonable | OK | Yes/no instead of a day count. |
| `daily_return_liechtenstein` | calculator (S1:centerOfLife__dailyReturnToLiechtenstein) | liable residents of Liechtenstein | OK | — |
| `non_return_days_over_45` | calculator (S1:centerOfLife__moreThanFortyFiveNonReturnDays); HR follow-up task (D-19) | Liechtenstein, no daily return | OK | Yes/no instead of a day count. |

Not questions (nothing collected), checked for completeness:
- `bring_permit_reminder` (notice): shows text only; deliberately no permit-type question to target it (D-05, D-18). No finding.
- Derived values `lives_in_switzerland`, `residence_country_group`, `source_tax_liable`, `tax_civil_status`,
  `pension_civil_status`, `insurance_start_date`, `has_children`, `tax_income_type`: computed from answers instead
  of asked; each is read by a consumer or a gate. No finding.
- Out of scope X-01 (photo) and X-05 (AHV): not collected. Good.

## Under-asked consumer inputs

Consumer inputs that our questions cannot fill for some people:

1. **Pension "Canton" for employees living abroad** (S2:P-01.canton, required: "Canton is required.", S2:P-06;
   Stefan in Konstanz, Liechtenstein employee, S3:T-48). `canton` is asked only of residents; for people abroad
   the field stays empty and HR gets `HR:task_pension_canton` (OQ-01). Needs the fund's answer; if it means
   workplace canton, HR fills it (D-15) and nothing more must be asked.
2. **Pension "Civil status" for registered partnership and separated** (S2:P-03: only Single / Married / Divorced
   / Widowed; required, S2:P-06). Not fillable by asking more: the portal has no matching option. Interim HR task
   `HR:task_pension_civil_status` (OQ-03, OQ-04).
3. **Pension "Spouse's date of birth" for separated employees**, if the fund says separated = Married
   (S2:P-05/P-07 require it for Married). `spouse_date_of_birth` is not asked of separated people (OQ-04), so HR
   would have to chase it.
4. **Pension "Spouse's date of birth" for divorced / widowed**, if the portal shows the field for them: not shown
   in any screenshot (S2 observation 9; OQ-05, low risk). Not asked today.
5. **Registered partner's "details" beyond the date of birth**: Anna does not know whether the fund wants "the
   partner's details too" (S3:T-36). Only the date of birth is collected provisionally (D-09); anything else the
   fund may want is not asked (OQ-03).

No under-asked input for the Zurich calculator: every one of its 22 questions is filled for every liable employee
(constant, derived or asked; `not_mapped: []`), and only qualifying children are omitted by design (D-14). For HR,
the spouse's nationality and permit Anna mentions (S3:T-46) are deliberately reduced to booleans (D-06); HR's actual
need — the liability check — is fully served by `HR:source_tax_liable` / `HR:source_tax_reason`.

## Counts per verdict

| Verdict | Count | Items |
|---|---|---|
| OK | 33 | all others |
| OVER-ASKED | 1 | `spouse_date_of_birth` (registered partners; product call on D-09) |
| TOO FINE | 0 | — |
| NOT NEEDED | 0 | — |
| SENSITIVE | 1 | `church_member` (minimal and explained; no change needed) |
| **Total questions** | **35** | |

Under-asked consumer inputs: 5 (all pension fund; all already covered by open questions OQ-01, OQ-03, OQ-04, OQ-05
with HR tasks or low-risk interim behaviour).

Gate (CLAUDE.md: 0 OVER-ASKED / NOT NEEDED): **not green** — 1 OVER-ASKED. It stems from human decision D-09, so it
goes to the human first (confirm D-09 as an accepted exception, or narrow `spouse_date_of_birth.ask_when` to
`civil_status == 'married'`), not directly to the `requirements-writer`.
