# Evidence audit — onboarding

Stage 5 (verify), `evidence-auditor`. Reviewed: every file in `requirements/onboarding/` against the normalised
sources `sources/S1-zh-calculator/{questions,tree,outcomes}.md`, `sources/S2-pension-portal/screens.md`,
`sources/S3-hr-meeting/turns.md`. `work/` and `crawl.json` were not read.

Method note: S1 leaf refs were checked against `tree.md` / `outcomes.md`. Three cited leaves are **not visible in the
normalised S1 files**: `S1:leaf:63`, `S1:leaf:76` (D-14, D-16, `fields/children.md`) and `S1:leaf:533` (D-02). Results
of paths through the per-child block are only visible where `outcomes.md` gives them as an example path.

## Item files

| item | verdict | problem |
|---|---|---|
| fields/address_country | SUPPORTED | S3:T-14 lists country; residence derivation is D-07. |
| fields/address_house_number | SUPPORTED | S3:T-14 "number". The "-" convention is the OQ-12 interim. |
| fields/address_postcode | SUPPORTED | S3:T-14. |
| fields/address_street | SUPPORTED | S3:T-14, T-16. "Main residence" meaning is D-07. |
| fields/address_town | SUPPORTED | S3:T-14. |
| fields/canton | DECIDED | Options, order and spelling match S2:P-02 (26). Asking it as the *residence* canton, only of residents, is D-15 (hedged, OQ-01/OQ-02). |
| fields/child_alternating_care | SUPPORTED | `ask_when` is equivalent to the three S1 shown-when conditions of `alternatingCustody`. |
| fields/child_common_household_other_parent | SUPPORTED | Matches both S1 conditions of `household`. |
| fields/child_custody_type | SUPPORTED | Matches S1 `parentalCareCustody` (minor, same household). |
| fields/child_group | DECIDED | Labels/mapping match S1 `childGroup`; dropping "weder noch" is D-14 (whose premise is WEAK, see D-14). |
| fields/child_has_custody | SUPPORTED | Matches S1 `parentalCare` (Ledig group, minor, not same household). |
| fields/child_in_same_household | SUPPORTED | S1 `childInSameHousehold`. |
| fields/child_main_financial_contributor | SUPPORTED | `ask_when` is equivalent to the five S1 conditions; option mapping exact. |
| fields/child_mainly_supported | SUPPORTED | Matches both S1 conditions of `financiallySupported`. |
| fields/child_shared_custody | SUPPORTED | Matches S1 `custody` (married group, minor, not same household). |
| fields/children | WEAK | States as fact that a "weder noch" child "gives exactly the same result as no child" and tells the employee "Other children do not change your source tax". Only cited evidence is `S1:leaf:63`, which is not in the normalised S1 files. `tree.md` shows only that a "weder noch" child ends its block with no further questions. It does not show the resulting tariff. The requirement does not say the evidence is indirect. |
| fields/church_member | SUPPORTED | S1 `religiousAffiliation`; leaf:31 (A0Y) vs leaf:35 (A0N) correct; boolean form is D-13. |
| fields/civil_status | SUPPORTED | Values cover S2:P-03 (4) and S1 `civilStatus` groups; 6-value list is D-08; Daniel S3:T-34/T-36 quoted correctly. |
| fields/daily_return_germany | SUPPORTED | S1 `dailyReturnToGermany`; Stefan/Konstanz S3:T-48. |
| fields/daily_return_liechtenstein | SUPPORTED | S1 `dailyReturnToLiechtenstein`; leaf:125 "Ja → keine Quellensteuerpflicht" correct. |
| fields/daily_return_reasonable | SUPPORTED | S1 `dailyReturnToCountryOfResidenceReasonable` (<100 km). |
| fields/date_of_birth | SUPPORTED | S2:P-01/P-03/P-06 (required, DD.MM.YYYY). |
| fields/date_of_birth — `validation` (value < first_working_day) | UNSUPPORTED | No source or decision states this rule. S2 shows no content checks at all (S2 obs. 21), and no decision introduces it. It blocks submission, so it is a product rule added without a source or decision. Low impact. |
| fields/first_name | SUPPORTED | S2:P-01/P-06; HR use from S3:T-13 (Anna's "Yes" to "Name, address"). |
| fields/first_working_day | SUPPORTED | S3:T-24 ("number one thing", confirm), T-26 (Julia), T-28; pre-fill is D-11. |
| fields/has_c_permit | SUPPORTED | S3:T-38/T-39 (Maria; "treated like Swiss people"). |
| fields/is_swiss | SUPPORTED | S3:T-10; asked only of residents per S3:T-48 + D-01/D-04. |
| fields/last_name | SUPPORTED | S2:P-01/P-06. |
| fields/non_return_days_over_45 | DECIDED | Question is S1; forward-looking "estimate" framing is D-19. leaf:216/217 correct. |
| fields/proof_non_return_days_over_60 | DECIDED | Question is S1 `gre3`; "not yet → No" is D-19. leaf:356 (L0N) / 357 (A0N) correct. |
| fields/residence_certificate_provided | DECIDED | Question is S1 `gre1_gre2`; "not yet → No" is D-19. leaf:212 (L0N) / 213 (A0N) correct. |
| fields/spouse_date_of_birth | SUPPORTED | Married: S2:P-05/P-07, S3:T-32. Registered partners: D-09. Not for divorced/widowed/separated: OQ-04/OQ-05. |
| fields/spouse_has_c_permit | SUPPORTED | S3:T-44, T-46; reduced to C yes/no by D-06; partners by D-10. |
| fields/spouse_has_income | SUPPORTED | S1 `partnerEmployed`, S3:T-44; leaf:47 (C) vs leaf:60 (B) correct. |
| fields/spouse_is_swiss | SUPPORTED | S3:T-44, T-46 (Tomás); D-06, D-10. |
| fields/spouse_lives_in_switzerland | SUPPORTED | S3:T-44 ("and that person lives here"), T-46; order D-06. |
| derived/has_children | SUPPORTED | S1 `withChildren`. |
| derived/insurance_start_date | SUPPORTED | S3:T-26 (1st of following month, Julia 15.03 → 01.04), T-28 (exception for the 1st); S2 "Must be the 1st of a month". |
| derived/lives_in_switzerland | DECIDED | Derivation from the address country is D-07; use for liability S3:T-48/T-49. |
| derived/pension_civil_status | SUPPORTED | S2:P-03 options; empty for RP/separated is backed by OQ-03/OQ-04. |
| derived/residence_country_group | SUPPORTED | S1 `centerOfLife__country` (3 options); leaf:66/71 "Anderes Land → no further question" correct. |
| derived/source_tax_liable | SUPPORTED | Rule follows S3's corrections in order: T-10 → T-38 → T-44 → T-48/T-49. That people abroad are always liable is D-01. Maria, Tomás and Stefan are represented correctly. |
| derived/tax_civil_status | SUPPORTED | S1 `civilStatus` groups (Getrennt with Ledig). |
| derived/tax_income_type | DECIDED | Not in sources as a fact; D-12. |
| notices/bring_permit_reminder | SUPPORTED | S3:T-42 (quote accurate), T-43; audience D-18, interim wording OQ-08. |

## Output mappings

| item | verdict | problem |
|---|---|---|
| hr_employer HR:first_name | SUPPORTED | S3:T-13/T-14. |
| hr_employer HR:last_name | SUPPORTED | S3:T-13/T-14. |
| hr_employer HR:address_street | SUPPORTED | S3:T-14, T-16. |
| hr_employer HR:address_house_number | SUPPORTED | S3:T-14. |
| hr_employer HR:address_postcode | SUPPORTED | S3:T-14. |
| hr_employer HR:address_town | SUPPORTED | S3:T-14. |
| hr_employer HR:address_country | SUPPORTED | S3:T-14. |
| hr_employer HR:first_working_day | SUPPORTED | S3:T-24. |
| hr_employer HR:source_tax_liable | SUPPORTED | S3:T-08/T-10/T-38/T-44/T-48; D-01, D-03. |
| hr_employer HR:source_tax_reason | SUPPORTED | Replaces Anna's manual check (S3:T-44); branches match the rule. |
| hr_employer HR:source_tax_next_step | DECIDED | D-16 (HR runs the calculator). |
| hr_employer HR:liechtenstein_result_note | DECIDED | D-02/OQ-11; reservation text matches S1 LI leaves. |
| hr_employer HR:task_cross_border_followup | DECIDED | D-19. |
| hr_employer HR:task_pension_canton | DECIDED | D-15/OQ-01. |
| hr_employer HR:task_pension_civil_status | DECIDED | D-08, OQ-03/OQ-04. |
| hr_employer HR:partner_date_of_birth | DECIDED | D-09. |
| pension_fund S2:P-01.first_name | SUPPORTED | |
| pension_fund S2:P-01.last_name | SUPPORTED | |
| pension_fund S2:P-01.date_of_birth | SUPPORTED | DD.MM.YYYY per S2 hint. |
| pension_fund S2:P-01.canton | DECIDED | D-15 (meaning unconfirmed, OQ-02). |
| pension_fund S2:P-01.insurance_start_date | SUPPORTED | S3:T-26/T-28 + S2 hint. |
| pension_fund S2:P-01.civil_status | SUPPORTED | Exact 4 labels (S2:P-03). |
| pension_fund S2:P-05.spouse_s_date_of_birth | SUPPORTED | Married only (S2:P-04 vs P-05/P-07). Lena and Marco examples reproduce S2 values exactly. |
| zh_source_tax S1:incomeType | DECIDED | D-12. |
| zh_source_tax S1:civilStatus | SUPPORTED | |
| zh_source_tax S1:religiousAffiliation | SUPPORTED | Exact labels. |
| zh_source_tax S1:partnerEmployed | SUPPORTED | `when` matches S1 shown-when. |
| zh_source_tax S1:withChildren | SUPPORTED | |
| zh_source_tax S1:child-N__childGroup | SUPPORTED | Exact labels ("weder noch" omitted per D-14). |
| zh_source_tax S1:child-N__childInSameHousehold | SUPPORTED | |
| zh_source_tax S1:child-N__parentalCareCustody | SUPPORTED | |
| zh_source_tax S1:child-N__parentalCare | SUPPORTED | |
| zh_source_tax S1:child-N__custody | SUPPORTED | |
| zh_source_tax S1:child-N__household | SUPPORTED | |
| zh_source_tax S1:child-N__alternatingCustody | SUPPORTED | |
| zh_source_tax S1:child-N__mainFinancialContributor | SUPPORTED | Exact labels. |
| zh_source_tax S1:child-N__financiallySupported | SUPPORTED | |
| zh_source_tax S1:centerOfLife__residenceInSwitzerland | SUPPORTED | Value from D-07 derivation. |
| zh_source_tax S1:centerOfLife__country | SUPPORTED | Exact labels; `when` matches. |
| zh_source_tax S1:centerOfLife__dailyReturnToGermany | SUPPORTED | |
| zh_source_tax S1:centerOfLife__gre1_gre2 | SUPPORTED | `when` matches S1. |
| zh_source_tax S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable | SUPPORTED | |
| zh_source_tax S1:centerOfLife__gre3 | SUPPORTED | |
| zh_source_tax S1:centerOfLife__dailyReturnToLiechtenstein | SUPPORTED | |
| zh_source_tax S1:centerOfLife__moreThanFortyFiveNonReturnDays | SUPPORTED | "22 questions, all mapped" verified against questions.md; order = tree.md order. |

## Decisions

| item | verdict | problem |
|---|---|---|
| D-01 | DECIDED | Reasoning holds (T-48 "doesn't matter what passport", T-49 "always ... Yes"). |
| D-02 | DECIDED | Reasoning holds. Cites `S1:leaf:533`, which is not in the normalised S1 files. The other leaves support it. |
| D-03 | DECIDED | Holds: every resident path in tree.md ends in a tariff (no liability test). |
| D-04 | DECIDED | Holds. Citation noise: S3:T-15/T-16 are about the address, not nationality. |
| D-05 | DECIDED | Holds. |
| D-06 | DECIDED | Holds; T-46 wording vs rule in T-44 correctly distinguished. |
| D-07 | DECIDED | Holds. |
| D-08 | DECIDED | Holds. |
| D-09 | DECIDED | Holds; T-36 uncertainty acknowledged. |
| D-10 | DECIDED | Holds (S1 groups RP with married). |
| D-11 | DECIDED | Holds. |
| D-12 | DECIDED | Holds. |
| D-13 | DECIDED | Holds. |
| D-14 | WEAK | The premise is that a "weder noch" child gives the same result as no child (S1-116, "verified on all 60 crawled end states"). It rests on `S1:leaf:63` and `S1:leaf:76`, and neither is in the normalised S1 files. tree.md only shows that the child block ends for "weder noch". The tariff after that is not shown. The tariffs without a child, such as A0Y and L0Y, appear among the child-block results, which fits the premise but does not prove it. |
| D-15 | DECIDED | Holds; weak evidence for "residence" openly stated. |
| D-16 | DECIDED | Holds. |
| D-17 | DECIDED | Holds. |
| D-18 | DECIDED | Holds. |
| D-19 | DECIDED | Holds. |

## Other statements

| item | verdict | problem |
|---|---|---|
| process.md "Navigation and saving" (answers saved on every "Next" so the employee can resume; stored answers deleted when a question becomes hidden; error texts "Please answer this question." / "Please enter a valid date ..."; the "I have no such children" tick-box) | UNSUPPORTED | No source, decision or format-contract rule (`pipeline/templates/SPEC_FORMAT.md` does not define them) covers these. They are UX and data-retention choices made without a decision, and they do not change what we ask, whom or when. Record them as a decision or mark them as builder's choice. |
| process.md "Changes after submission" | DECIDED | This is the OQ-06 interim behaviour, which is flagged as open. |

## Scenarios (`scenarios.yaml`), checked against tree.md / outcomes.md

| item | verdict | problem |
|---|---|---|
| julia_start_mid_month | SUPPORTED | 15.03 → 01.04 (S3:T-26). |
| maria_c_permit | SUPPORTED | S3:T-38. |
| tomas_spouse_exception | SUPPORTED | S3:T-44. |
| stefan_konstanz_swiss_abroad | SUPPORTED | A0N = leaf:213 path. |
| liechtenstein_daily_return | SUPPORTED | leaf:125. |
| liechtenstein_over_45_days | SUPPORTED | leaf:217. |
| liechtenstein_45_days_or_fewer | SUPPORTED | leaf:216. |
| daniel_registered_partnership | SUPPORTED | S3:T-34/T-36; nationality marked assumed. |
| lena_keller_portal_example | SUPPORTED | S2:P-03/P-04 values. |
| marco_rossi_portal_example | SUPPORTED | S2:P-05 values. |
| edge_start_on_first | SUPPORTED | S3:T-28. |
| edge_swiss_resident_no_tax_questions | SUPPORTED | |
| edge_b_permit_single_with_child | SUPPORTED | H1N = outcomes.md example path leaf:244. |
| edge_german_commuter_gre1 | SUPPORTED | leaf:212. |
| edge_german_no_daily_return_reasonable | SUPPORTED | L0Y = leaf:349. |
| edge_german_return_not_reasonable | SUPPORTED | leaf:215. |
| edge_german_proof_provided | SUPPORTED | leaf:357. |
| edge_other_country_resident | SUPPORTED | leaf:71. |
| edge_married_spouse_abroad | SUPPORTED | leaf:84. |
| edge_married_spouse_no_c_permit | SUPPORTED | leaf:88. |
| edge_registered_partner_c_permit | SUPPORTED | D-10. |
| edge_separated | SUPPORTED | A0Y = leaf:31. |
| edge_adult_child_away | SUPPORTED | A1N = outcomes.md example path leaf:250. |
| edge_two_children_single | UNSUPPORTED | The scenario asserts `calculator_result: 'Tarif: H1N'` for two children. Per OQ-07 and D-16, the crawl never reached an end state with two or more children, so this result was never observed. It conflicts with the package's own OQ-07. Drop the expected result or mark it as not determinable. |
| edge_married_child_elsewhere | WEAK | The expected `Tarif: C0N` comes from a child-block path whose result is not visible in the normalised S1 files. |
| edge_single_child_elsewhere_no_custody | WEAK | The expected `Tarif: A0N` comes from a child-block path whose result is not visible in the normalised S1 files. |
| edge_single_child_elsewhere_alternating | WEAK | The expected `Tarif: H1N` comes from a child-block path whose result is not visible in the normalised S1 files. |

## Lost content

I read each source end to end: S3 turns T-01..T-55, S2 P-01..P-07 with observations 1-22, and S1 questions, tree and
outcomes. I checked the points below specifically:

- Later corrections: the C-permit exception (T-38), the spouse exception (T-44), people abroad liable whatever their passport (T-48/T-49), the photo withdrawn (T-20 → X-01) and the start-on-the-1st exception (T-28). All are reflected.
- Persons whose outcome is stated: Julia, Maria, Tomás, Stefan, the Liechtenstein employee, Daniel, Lena Keller and Marco Rossi. Each is reflected in an item, OQ or scenario. The Liechtenstein conflict is handled by D-02 and OQ-11.
- Consumer-required values: all 7 portal fields, with gaps covered by OQ-01, OQ-03, OQ-04 and OQ-05. All 22 calculator questions. HR's address, first working day, source-tax status, permit reminder, Zurich-for-all (X-04) and laptops out (X-02).
- Unknowns: portal behaviour for Divorced/Widowed (OQ-05), the canton's meaning (OQ-02), the withChildren wording (OQ-09), two or more children (OQ-07) and the hand-over (OQ-10).

**Lost items: none.**

## Summary
SUPPORTED 96 · DECIDED 33 · WEAK 5 · UNSUPPORTED 3 · DISTORTED 0 · lost content 0
