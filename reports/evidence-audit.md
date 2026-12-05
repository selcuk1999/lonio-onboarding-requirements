# Evidence audit — onboarding (stage 5, round 2)

Reviewer: `evidence-auditor`. Scope: `requirements/onboarding/` (all files) checked against
`sources/S1-zh-calculator/` (questions.md, tree.md, outcomes.md, leaves.md), `sources/S2-pension-portal/screens.md`
and `sources/S3-hr-meeting/turns.md`. `work/` and `reports/` were not read. D-20..D-22 come from a review round and
were judged by whether their reasoning holds against the sources.

Independent checks that I ran:
- `python3 pipeline/checks/verify_d14.py` → "60 'weder noch' end states give the same result as no child, 0 differ,
  0 without a twin". I also re-did the check from `leaves.md` alone. I parsed all 1010 end states, replaced
  `withChildren="Ja"` + `child-1__childGroup="weder noch"` with `withChildren="Nein"` and looked up the twin: 60 same,
  0 differ, 0 missing. No end state has a `child-2` answer, so only one child was crawled, as D-16 and OQ-07 say.
- Liechtenstein reservation (zh_source_tax "Result", `HR:liechtenstein_result_note`, OQ-11): 303 of 303 end states
  with `centerOfLife__country="Liechtenstein"` carry "Unter Vorbehalt des Doppelbesteuerungsabkommens", and 0 other
  end states do. "Grundsätzlich keine Quellensteuerpflicht" occurs only on Liechtenstein paths.
- Every cited leaf that a requirement, decision or scenario uses for a result claim was looked up in `leaves.md`
  (5, 31, 33, 35, 47, 52, 60, 63, 66, 71, 76, 84, 86, 88, 101, 121, 125, 189, 198, 208, 210, 211, 212, 213, 215,
  216, 217, 219, 242, 244, 250, 267, 279, 297, 343, 349, 356, 357, 444, 458, 533, 609, 653). Each one says what is
  claimed.
- I compared every per-child `ask_when` with the "Shown when" conditions in `questions.md`, including the
  civil-status-specific ones (`parentalCare` / `custody` / `mainFinancialContributor`). They are equivalent.
- I compared all 22 calculator questions in `questions.md` with `outputs/zh_source_tax.md`. All 22 are mapped, and
  the German question texts, section names and option labels match the catalogue verbatim.

## Item files

| item | verdict | problem |
|---|---|---|
| fields/first_working_day | SUPPORTED | S3:T-24 (number one thing, confirm), S3:T-26 (moves). Pre-fill comes from D-11 and the edit window from D-21. |
| fields/first_name | SUPPORTED | S2:P-01/P-06 required. HR: S3:T-13 "Name, address…" answered "Yes". |
| fields/last_name | SUPPORTED | Same as first_name. |
| fields/date_of_birth | SUPPORTED | S2:P-01, P-03, P-06. There is no extra content check (S2 obs. 21). |
| fields/address_street | SUPPORTED | S3:T-14, T-16. Using one address as the main residence is D-07. |
| fields/address_house_number | SUPPORTED | S3:T-14 "number". The "-" for no house number is the interim behaviour of OQ-12. |
| fields/address_postcode | SUPPORTED | S3:T-14. |
| fields/address_town | SUPPORTED | S3:T-14. |
| fields/address_country | SUPPORTED | S3:T-14 (country), S3:T-48 (abroad), S1:centerOfLife__residenceInSwitzerland / __country. |
| fields/canton | DECIDED | D-15. The 26 options match S2:P-02 verbatim and in order. The residence meaning is weak, and the file says so (OQ-01, OQ-02). |
| fields/civil_status | DECIDED | D-08. The six values map to S2:P-03 (4 options) and S1:civilStatus (2 groups incl. "Getrennt", "eingetragene Partnerschaft"). |
| fields/spouse_date_of_birth | DECIDED | Married: S2:P-05/P-07, S3:T-32. Registered partner: D-09 / D-22, an over-ask that the file states openly. Divorced / widowed are OQ-05. |
| fields/is_swiss | DECIDED | D-04. S3:T-10 "Swiss passport". Not asked abroad: S3:T-48 + D-01. |
| fields/has_c_permit | SUPPORTED | S3:T-38, T-39 (Maria). Boolean granularity is D-05. |
| fields/spouse_lives_in_switzerland | SUPPORTED | S3:T-44, T-46. Order and granularity are D-06; registered partners are covered by D-10. |
| fields/spouse_is_swiss | SUPPORTED | S3:T-44, T-46 (Tomás), with D-06 and D-10. |
| fields/spouse_has_c_permit | SUPPORTED | S3:T-44, T-46, with D-06 and D-10. |
| fields/church_member | DECIDED | D-13. S1:religiousAffiliation has 2 options. Y/N suffix: leaf:31 A0Y vs leaf:35 A0N. |
| fields/spouse_has_income | SUPPORTED | S1:partnerEmployed is shown only for the married group. S3:T-44 "whether the husband or wife works". leaf:47 C0Y vs leaf:60 B0Y. |
| fields/children | DECIDED | D-14 (premise verified 60/60). Ja/Nein completeness: S1:withChildren. Counting the spouse's children for the married group follows the long wording and is flagged in OQ-09 (see note N-1). |
| fields/child_group | DECIDED | D-14 drops "weder noch". The other labels are verbatim from S1:child-N__childGroup. |
| fields/child_in_same_household | SUPPORTED | S1: shown for both age groups. |
| fields/child_custody_type | SUPPORTED | S1:child-N__parentalCareCustody is shown when minor and in the same household. Options are verbatim. |
| fields/child_has_custody | SUPPORTED | S1:child-N__parentalCare is shown when minor, not in the household and in group "Ledig, …". |
| fields/child_shared_custody | SUPPORTED | S1:child-N__custody is shown when minor, not in the household and in group "Verheiratet …". |
| fields/child_common_household_other_parent | SUPPORTED | S1:child-N__household, both "shown when" branches. |
| fields/child_alternating_care | SUPPORTED | S1:child-N__alternatingCustody, all 3 branches. |
| fields/child_main_financial_contributor | SUPPORTED | S1:child-N__mainFinancialContributor, all 5 branches. |
| fields/child_mainly_supported | SUPPORTED | S1:child-N__financiallySupported, both branches. |
| fields/daily_return_germany | SUPPORTED | S1:centerOfLife__dailyReturnToGermany. S3:T-48 (Stefan), T-50. |
| fields/residence_certificate_provided | DECIDED | Question: S1:centerOfLife__gre1_gre2 (leaf:212 L0N / leaf:213 A0N). "Not yet" → No is D-19. |
| fields/daily_return_reasonable | SUPPORTED | S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable (<100 km). |
| fields/proof_non_return_days_over_60 | DECIDED | Question: S1:centerOfLife__gre3 (leaf:356 L0N / leaf:357 A0N). "Not yet" → No is D-19. |
| fields/daily_return_liechtenstein | SUPPORTED | S1:centerOfLife__dailyReturnToLiechtenstein. "Ja" leads to no liability (leaf:125). The result is handled by D-02. |
| fields/non_return_days_over_45 | DECIDED | Question: S1:centerOfLife__moreThanFortyFiveNonReturnDays (leaf:216 / leaf:217). The forward estimate and the HR re-run task are D-19. |
| derived/has_children | DECIDED | D-14. Ja/Nein comes from S1:withChildren. See note N-1 on the wording per group. |
| derived/insurance_start_date | SUPPORTED | S3:T-26 (1st of the following month), corrected by S3:T-28 (on the 1st, that day). S2:P-01 hint "Must be the 1st of a month." |
| derived/lives_in_switzerland | DECIDED | D-07 derives residence from the address country. S3:T-48/49, S1:residenceInSwitzerland. |
| derived/pension_civil_status | DECIDED | D-08 mapping. Exact portal labels (S2:P-03). Registered partnership and separated give `None` (OQ-03, OQ-04). |
| derived/residence_country_group | SUPPORTED | S1:centerOfLife__country has 3 options. "Anderes Land" gets no follow-up question (leaf:66, leaf:71). |
| derived/source_tax_liable | SUPPORTED | It is the final state of the S3 corrections: T-10 → T-38 → T-44 → T-48/T-49. Abroad is always liable (D-01). Registered partners are covered by D-10. |
| derived/tax_civil_status | SUPPORTED | S1:civilStatus has 2 groups. Separated goes into "Ledig, Geschieden, Getrennt, …" verbatim. |
| derived/tax_income_type | DECIDED | D-12. |
| notices/bring_permit_reminder | DECIDED | S3:T-42 asks for it. Audience is D-18. The interim wording is OQ-08 (S3:T-43 "wording later"). |

## Output mappings

### outputs/hr_employer.md
| item | verdict | problem |
|---|---|---|
| HR:first_name | SUPPORTED | S3:T-13, T-14. |
| HR:last_name | SUPPORTED | S3:T-13, T-14. |
| HR:address_street | SUPPORTED | S3:T-14, T-16. |
| HR:address_house_number | SUPPORTED | S3:T-14. |
| HR:address_postcode | SUPPORTED | S3:T-14. |
| HR:address_town | SUPPORTED | S3:T-14. |
| HR:address_country | SUPPORTED | S3:T-14. The ISO code is shown to HR as the country name. |
| HR:first_working_day | SUPPORTED | S3:T-24. |
| HR:source_tax_liable | SUPPORTED | S3:T-08/T-10/T-38/T-44/T-48. "Liable" means "must answer the calculator" (D-03). |
| HR:source_tax_reason | SUPPORTED | It encodes the S3 rule branches and replaces the manual check Anna describes in S3:T-44 ("I always have to check that one by hand"). |
| HR:source_tax_next_step | DECIDED | D-16: HR runs the calculator (S3:T-12). |
| HR:liechtenstein_result_note | DECIDED | D-02 / OQ-11. The reservation claim is verified on 303/303 LI end states. |
| HR:task_cross_border_followup | DECIDED | D-19. |
| HR:task_pension_canton | DECIDED | D-15 / OQ-01. S2:P-02 has Swiss cantons only. People abroad: S3:T-48. |
| HR:task_pension_civil_status | DECIDED | D-08 / OQ-03, OQ-04. S2:P-03 has 4 options. Daniel: S3:T-34/36. |
| HR:partner_date_of_birth | DECIDED | D-09 / D-22. |

### outputs/pension_fund.md
| item | verdict | problem |
|---|---|---|
| S2:P-01.first_name | SUPPORTED | S2:P-01, P-06. |
| S2:P-01.last_name | SUPPORTED | S2:P-01, P-06. |
| S2:P-01.date_of_birth | SUPPORTED | DD.MM.YYYY (S2:P-01 hint, obs. 13). |
| S2:P-01.canton | DECIDED | D-15. Mapped only for residents. Abroad: OQ-01. |
| S2:P-01.insurance_start_date | SUPPORTED | S2:P-01 hint, S3:T-26/T-28. Examples P-03/P-05 are on the 1st. |
| S2:P-01.civil_status | DECIDED | D-08. Exact portal labels. Registered partnership and separated are not mapped (OQ-03, OQ-04). |
| S2:P-05.spouse_s_date_of_birth | SUPPORTED | Shown and required for Married (S2:P-05, P-07; obs. 7–8). S3:T-32. Divorced / widowed are OQ-05. |

### outputs/zh_source_tax.md
| item | verdict | problem |
|---|---|---|
| S1:incomeType | DECIDED | D-12 (X-03). |
| S1:civilStatus | SUPPORTED | S1:civilStatus groups. Mapping from D-08. |
| S1:religiousAffiliation | DECIDED | D-13. |
| S1:partnerEmployed | SUPPORTED | Shown only for the married group (S1). |
| S1:withChildren | DECIDED | D-14 (`has_children`). Wording variants: see note N-1. |
| S1:child-N__childGroup | DECIDED | D-14. "weder noch" is never produced. |
| S1:child-N__childInSameHousehold | SUPPORTED | Verbatim. |
| S1:child-N__parentalCareCustody | SUPPORTED | Verbatim. The note that it is easily confused with parentalCare / custody is correct (questions.md). |
| S1:child-N__parentalCare | SUPPORTED | Verbatim. Group "Ledig, …" only. |
| S1:child-N__custody | SUPPORTED | Verbatim. Its question text "Geteiltes Sorgerecht" equals an option label of parentalCareCustody, as the file states. |
| S1:child-N__household | SUPPORTED | Verbatim. |
| S1:child-N__alternatingCustody | SUPPORTED | Verbatim. |
| S1:child-N__mainFinancialContributor | SUPPORTED | Verbatim. |
| S1:child-N__financiallySupported | SUPPORTED | Verbatim. |
| S1:centerOfLife__residenceInSwitzerland | SUPPORTED | Verbatim. Derived via D-07. |
| S1:centerOfLife__country | SUPPORTED | Verbatim, 3 options. |
| S1:centerOfLife__dailyReturnToGermany | SUPPORTED | The question text is the non-Ersatzeinkünfte variant listed in questions.md (see note N-1). |
| S1:centerOfLife__gre1_gre2 | DECIDED | D-19 ("not yet" → Nein). |
| S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable | SUPPORTED | Verbatim variant (N-1). |
| S1:centerOfLife__gre3 | DECIDED | D-19. |
| S1:centerOfLife__dailyReturnToLiechtenstein | SUPPORTED | Verbatim variant (N-1). The result is handled by D-02. |
| S1:centerOfLife__moreThanFortyFiveNonReturnDays | DECIDED | D-19 (estimate). |

The mapping order follows the calculator order in tree.md: incomeType → civilStatus → religiousAffiliation →
partnerEmployed → withChildren → child block → centerOfLife. "Every one of the 22 calculator questions is mapped"
is correct.

## Decisions

| item | verdict | problem |
|---|---|---|
| D-01 | DECIDED | The last statement is explicit: S3:T-48 ("doesn't matter what passport") and T-49 ("always … Yes"). The reasoning holds. |
| D-02 | DECIDED | The C-02 premise is verified: LI daily return or ≤45 days gives "Grundsätzlich keine Quellensteuerpflicht" (leaf:125, 216, 121, 171, 198, 267, 279, 211, 297, 343, 444, 458, 533). The remaining uncertainty is kept open as OQ-11. |
| D-03 | DECIDED | S3:T-08 (Swiss annoyed). The calculator has no liability test for residents (its CH paths always give a tariff, e.g. leaf:31). |
| D-04 | DECIDED | S3:T-10, T-48. The reasoning holds. Minor: cites S3:T-15/T-16 (address turns), which are not relevant to nationality. |
| D-05 | DECIDED | S3:T-38. Only the C permit changes liability. |
| D-06 | DECIDED | S3:T-44 rule, S3:T-46 request. The reduction is justified. |
| D-07 | DECIDED | S3:T-14/T-16 postal address, S3:T-48 residence abroad, S1 residence questions. |
| D-08 | DECIDED | S2:P-03 (4 options), S1:civilStatus (registered partnership, separated), S3:T-34 (Daniel). |
| D-09 | DECIDED | S3:T-36 (unknown); chasing is the pain (S3:T-04, T-46). Provisional. |
| D-10 | DECIDED | S1:civilStatus groups registered partnership with married. S3:T-44 says "married". The reasoning holds. |
| D-11 | DECIDED | S3:T-24 (confirm), T-26/T-28 (rule), S2:P-01 (1st of month). |
| D-12 | DECIDED | S1:incomeType split. Onboarding is for salaried hires (S3:T-03, T-12). |
| D-13 | DECIDED | S1:religiousAffiliation has 2 options. |
| D-14 | DECIDED | The premise is re-verified 60/60 (script and independent leaves.md parse). The examples leaf:63=31, 86=35, 76=47, 101=60, 208=121 are correct. Multiple children are not covered by the premise, and OQ-07 keeps that open. |
| D-15 | DECIDED | It acknowledges weak evidence (section "Employee"; Lena = Zurich, Marco = Bern; S3:T-06 "mostly here in Zurich") and has a switch rule. |
| D-16 | DECIDED | S3:T-12. Only child-1 was crawled (verified: no child-2 in leaves.md). |
| D-17 | DECIDED | The dependency order is consistent with the ask_when expressions. |
| D-18 | DECIDED | S3:T-42. Nationality is unknown for people abroad (D-04), so the conditional wording is justified. |
| D-19 | DECIDED | The calculator needs an answer for gre1_gre2, gre3 and the 45 days (questions.md). S3:T-50. |
| D-20 | DECIDED | Reasoning holds. S1–S3 say nothing about invitation, login, resume or the HR view. S3:T-03/T-04 only set the goal ("give us everything once"). Treating these as the platform's job and defining an explicit interface adds no invented product rules. |
| D-21 | DECIDED | Reasoning holds. S3:T-24 ("moves more often than you'd think") and T-26 (Julia: the fund kept a stale date) show the need. Re-running the same logic and creating "Update <consumer>" tasks targets exactly the failure in T-26. Editing *any* answer goes beyond the source example, but that is a product choice taken explicitly, not an evidence claim. |
| D-22 | DECIDED | Reasoning holds. S2:P-05 vs P-04 shows the field only for Married. Divorced, widowed and registered partnership are never shown, and S3:T-36 says nobody knows what the fund wants. Keeping the over-ask provisionally, tied to OQ-03, is consistent with D-09 and is documented in the item. |

## Other files (not counted in the summary)

| item | verdict | problem |
|---|---|---|
| process.md (steps, logic, interface, D-21 section) | SUPPORTED / DECIDED | Steps follow D-17, the interface D-20 and changes D-21. Builder defaults are marked as non-requirements. The Julia example labels its earlier date (01.03.2026) as assumed (see N-2). |
| README.md | SUPPORTED | It agrees with the items. Index tables match the front matter I read. |
| open-questions.md OQ-01..OQ-13 | SUPPORTED | Context and citations check out. OQ-09 relies on S1:node:8/9 (N-1). |
| X-01 photo | SUPPORTED | S3:T-18 → withdrawn in T-20 / T-21. |
| X-02 laptops | SUPPORTED | S3:T-42. |
| X-03 Ersatzeinkünfte | DECIDED | D-12. leaf:5 G, leaf:52 Q. |
| X-04 other cantons | SUPPORTED | S3:T-12, T-13. |
| X-05 AHV | SUPPORTED | No S1/S2/S3 unit asks for AHV data. The exclusion itself rests on the challenge brief, which is outside the source set. It adds no requirement, so there is no finding. |
| X-06 platform shell | DECIDED | D-20. |
| scenarios.yaml | SUPPORTED | Personas match S3: Maria C permit, Tomás B permit + Swiss wife in Winterthur, Stefan Swiss in Konstanz, LI warehouse employee, Julia 15.03 → 01.04, Daniel registered partnership. The portal examples match S2:P-04/P-05. Every cited result leaf matches the scenario's calculator_result. Assumed facts are listed under `assumed`. |

## Notes (no verdict change)
- **N-1. Wording variants cited by `S1:node:<n>`.** The `withChildren` variant per civil-status group (`question_de_variants`, `has_children`, OQ-09) and the cross-border `question_de_note`s cite crawled nodes (S1:node:8, 9, 11, 16, 26, 34, 53, 62, 65, 116, 122, 202). These nodes are in crawl.json, outside the cite-able md sources. questions.md lists both wordings verbatim but does not say which branch shows which. The assignment still follows from the wording itself: "während oder vor Bezug der Ersatzeinkünfte" fits only the Ersatzeinkünfte branch, and "der Ehegatten bzw. Partner" fits only the married group. The option labels are identical, so the value HR clicks does not depend on it. Not counted as WEAK.
- **N-2. Julia example.** `process.md` labels the earlier date 01.03.2026 as assumed. `outputs/hr_employer.md` repeats the same "01.03.2026 → 01.04.2026" example with "e.g." but without the word "assumed". S3:T-26 states only the new date (15 March) and the 1 April insurance start, and its context ("they get out a week earlier") suggests the date moved earlier, not later. The example only illustrates the format, but adding "(earlier date assumed)" in hr_employer.md would avoid a misleading reading.
- **N-3. D-04 sources.** D-04 lists S3:T-15/T-16 (address turns), which are not relevant to nationality. Harmless.

## Lost content
I read all three sources end to end: S3 T-01..T-55; S2 P-01..P-07 and observations 1–22; S1 all 22 questions, the tree,
all outcomes, and the cited and sampled end states.

I checked the corrections:
- non-Swiss (T-10) → except C permit (T-38) → except spouse (T-44) → abroad always (T-48/49)
- insurance start (T-26 → T-28)
- photo (T-18 → T-20)

I checked the exceptions:
- the 1st of the month
- passport does not matter abroad
- Liechtenstein no-liability results

I checked the named people with stated outcomes: Maria, Tomás, Stefan, the Liechtenstein employee, Julia, Daniel,
Lena Keller and Marco Rossi.

I checked the values that consumers require:
- every portal field required, DD.MM.YYYY, 1st of the month
- 26 cantons, 4 civil statuses
- a complete postal address
- every shown calculator question answered with a verbatim label

Each of these is reflected as a requirement, decision, open question or exclusion.

The remaining turns do not change what we ask, whom we ask or when:
- T-06: headcount
- T-40: payroll numbers offer
- T-52/T-53: delivery timing

**Lost items: none.**

**Summary:** 111 rows (44 items, 45 output mappings, 22 decisions): SUPPORTED 59, DECIDED 52, WEAK 0, UNSUPPORTED 0, DISTORTED 0; lost content 0.
