# Concepts — onboarding data model (stage 2, reconciler)

One section per future item (question, derived value or notice). Ids are proposals for the writer.
Consumers: `pension_fund` (Pensionskasse Muster portal, S2), `zh_source_tax` (Zurich calculator, S1,
operated by HR, S3-006), `hr_employer` (Muster AG HR, S3).

Conventions used below
- Expressions use the SPEC_FORMAT §3 language. A question that is not asked is `None`.
- Country values are ISO-3166 alpha-2 codes (`'CH'`, `'DE'`, `'LI'`, ...): the `country` type.
- "Calculator label" = exact German option label from `sources/S1-zh-calculator/questions.md`.
- Every condition that is a product choice (not stated by a source) points to a `D-nn` in
  `decisions-proposed.md`. Conflicts are `C-nn` (`conflicts.md`), gaps `G-nn` (`gaps.md`).
- The proposed conditions assume the **recommended** option of each D-nn. Where another option would
  change a condition, the D-nn says which.

## Step structure (proposal, D-17)

| # | Step id | Shown when | Asks | Why here |
|---|---|---|---|---|
| 1 | `start` | always | `first_working_day` | "number one thing" for HR and the fund (S3-013); everything else is independent of it |
| 2 | `personal` | always | `first_name`, `last_name`, `date_of_birth` | fund always needs them (S2-003, S2-005, S2-007) |
| 3 | `address` | always | `address_street`, `address_house_number`, `address_postcode`, `address_town`, `address_country`, `canton` | the country decides residence, which decides who must answer the nationality / permit questions and which cross-border questions apply (S3-036, S3-038, S1-019) |
| 4 | `family` | always | `civil_status`, `spouse_date_of_birth` | fund needs civil status for everyone (S2-017); the spouse exception and the calculator branch depend on it (S3-029, S1-016) |
| 5 | `tax_status` | `lives_in_switzerland` | `is_swiss`, `has_c_permit`, `spouse_lives_in_switzerland`, `spouse_is_swiss`, `spouse_has_c_permit` | decides `source_tax_liable` before any calculator question is shown (S3-002) |
| 6 | `source_tax` | `source_tax_liable` | `church_member`, `spouse_has_income`, `has_children`, `children` (per child), cross-border questions | only people liable to source tax see it (S3-002, S3-023, S3-029) |
| 7 | `finish` | always | notice `bring_permit_reminder` (conditional), summary and confirmation | reminder must come at the end, with the start date (S3-027) |

The order puts the deciding questions (residence → civil status → nationality / permit / spouse) before the
follow-up questions that depend on them. Step 5 is skipped completely for people living abroad (D-01, D-04).

---

## Step 1 — start

### `first_working_day`
- **Kind:** question · **Type:** date, `DD.MM.YYYY` · **Granularity:** a single date; needed exactly (the insurance start is computed from the day).
- **Consumers:**
  - `hr_employer`: always; HR needs the first working day and asks the employee to confirm it because it moves (S3-013, S3-014). Representation: date.
  - `pension_fund`: indirectly, through `insurance_start_date` (S3-013, S3-015, S3-017).
- **ask_when:** `true` · **required_when:** `true`.
- **Depends on:** nothing.
- **Notes:** the employee confirms the date (S3-014). Whether HR pre-fills it from the contract is G-08 / D-11.
  Changes after submission (Julia, S3-016) are G-07.

### `insurance_start_date`
- **Kind:** derived · **Type:** date, `DD.MM.YYYY`.
- **Compute:** `first_working_day if day(first_working_day) == 1 else first_day_of_next_month(first_working_day)`
  (S3-015 superseded by S3-017; C-05).
- **Consumers:** `pension_fund`: always required, field "Insurance start date", format `DD.MM.YYYY`, must be the 1st of a month
  (S2-012, S2-013, S2-014, S2-015). The rule always yields a 1st, so the portal hint is always met.
- **Depends on:** `first_working_day`.
- **Checks:** Julia 15.03 → 01.04 (S3-016); a start on the 1st stays that day (S3-017); Lena Keller 01.05.2026 and
  Marco Rossi 01.06.2026 are consistent with any first working day in the month before (S2-025, S2-026).
- **Why derived:** never asked; asking would duplicate `first_working_day` and invite inconsistent answers (D-11).

---

## Step 2 — personal

### `first_name`
- **Kind:** question · **Type:** string.
- **Consumers:** `pension_fund` always, field "First name", required (S2-002, S2-003). `hr_employer`: needed to address
  posted documents "the way you would write it on an envelope" (S3-008, S3-010; Leo asks "Name, address, that kind of thing?" and Anna answers "Yes", S3:T-13, S3:T-14).
- **ask_when:** `true` · **required_when:** `true`.

### `last_name`
- **Kind:** question · **Type:** string.
- **Consumers:** `pension_fund` always, field "Last name", required (S2-004, S2-005). `hr_employer`: as for `first_name` (S3-010).
- **ask_when:** `true` · **required_when:** `true`.

### `date_of_birth`
- **Kind:** question · **Type:** date, `DD.MM.YYYY`.
- **Consumers:** `pension_fund` always, field "Date of birth", required, `DD.MM.YYYY` (S2-006, S2-007, S2-008).
  Not read by the calculator (no age question in S1) nor stated by HR.
- **ask_when:** `true` · **required_when:** `true`.

---

## Step 3 — address

The address is asked once and serves three purposes: postal address for HR (S3-008, S3-009, S3-010), residence
for source-tax liability (S3-036, S3-038) and the calculator's residence questions (S1-008, S1-017). This only works
if the address is the employee's main residence (C-06, D-07).

### `address_street`
- **Kind:** question · **Type:** string. **Consumers:** `hr_employer`, always (S3-008, S3-009).
- **ask_when:** `true` · **required_when:** `true`.

### `address_house_number`
- **Kind:** question · **Type:** string (numbers like "12a"). **Consumers:** `hr_employer`, always (S3-009: "Street, number, postcode, town, country").
- **ask_when:** `true` · **required_when:** `true` (HR: "it has to be complete", S3-008). Edge case: addresses without
  a house number are not covered by the source (writer may allow an explicit "no number" option; not decided).

### `address_postcode`
- **Kind:** question · **Type:** string (foreign postcodes differ in format). **Consumers:** `hr_employer`, always (S3-009).
- **ask_when:** `true` · **required_when:** `true`.

### `address_town`
- **Kind:** question · **Type:** string. **Consumers:** `hr_employer`, always (S3-009).
- **ask_when:** `true` · **required_when:** `true`.

### `address_country`
- **Kind:** question · **Type:** country (ISO alpha-2).
- **Consumers:** `hr_employer`, always (S3-009). Also the input for `lives_in_switzerland` and `residence_country_group`
  (S3-038, S1-008, S1-017).
- **ask_when:** `true` · **required_when:** `true`.

### `lives_in_switzerland`
- **Kind:** derived · **Type:** boolean.
- **Compute:** `address_country == 'CH'` (D-07).
- **Consumers:**
  - `zh_source_tax`: liability rule "living abroad and working here always does it" (S3-036, S3-037, S3-038);
    calculator `centerOfLife__residenceInSwitzerland` = "Ja" / "Nein" when the person is liable (S1-008, S1-009, S1-010).
  - controls `is_swiss`, `has_c_permit`, `canton`.
- **Depends on:** `address_country`. **Relies on:** the address being the main residence (Hauptwohnsitz) (C-06).

### `residence_country_group`
- **Kind:** derived · **Type:** enum `DE` / `LI` / `other` (None when living in Switzerland).
- **Compute:** `None if address_country == 'CH' else ('DE' if address_country == 'DE' else ('LI' if address_country == 'LI' else 'other'))`.
- **Consumers:** `zh_source_tax`: `centerOfLife__country` (Wohnsitzstaat), asked by the calculator only when residence is not in
  Switzerland; labels "Deutschland" / "Liechtenstein" / "Anderes Land" (S1-017, S1-018, S1-019). It also decides which
  cross-border questions apply (S1-068, S1-084; "Anderes Land" gets none, S1-098).
- **Granularity:** the calculator distinguishes only three values, which we derive from the country HR already needs; no extra question.
- **Depends on:** `address_country`.

### `canton`
- **Kind:** question · **Type:** enum, the 26 options of the portal in portal order and spelling: Aargau, Appenzell Ausserrhoden,
  Appenzell Innerrhoden, Basel-Landschaft, Basel-Stadt, Bern, Fribourg, Geneva, Glarus, Graubünden, Jura, Lucerne, Neuchâtel,
  Nidwalden, Obwalden, Schaffhausen, Schwyz, Solothurn, St. Gallen, Thurgau, Ticino, Uri, Valais, Vaud, Zug, Zurich (S2-011).
- **Consumers:** `pension_fund`: always required, field "Canton" in section "Employee" (S2-009, S2-010, S2-011). The meaning
  (residence or workplace) is not stated (G-02). Lena Keller = Zurich, Marco Rossi = Bern (S2-025, S2-026).
  `zh_source_tax` does **not** need it: Zurich is used for everybody (S3-007, X-04).
- **ask_when (proposed):** `address_country == 'CH'` · **required_when:** `true` (D-15).
- **Not fillable:** for people living abroad (Stefan in Konstanz, the Liechtenstein warehouse employee, S3-039, S3-040) the
  mandatory list has no valid value if the canton means residence (G-01).
- **Why asked, not derived:** a postcode → canton table is not in any source (D-15).

---

## Step 4 — family

### `civil_status`
- **Kind:** question · **Type:** enum (superset, D-08):
  `single` · `married` · `registered_partnership` · `separated` · `divorced` · `widowed`.
- **Consumers and representations:**
  - `pension_fund`: always required, list Single / Married / Divorced / Widowed (S2-016, S2-017, S2-018; Anna's memory S3-020
    confirmed by S2). See `pension_civil_status`.
  - `zh_source_tax`: when liable; two grouped values "Verheiratet oder eingetragene Partnerschaft" /
    "Ledig, Geschieden, Getrennt, Verwitwet" (S1-005, S1-006, S1-007). See `tax_civil_status`.
  - spouse exception of the liability rule (S3-029, S3:T-44) and `spouse_date_of_birth` (S3-019, S2-020).
- **Why this superset:** the fund needs single / divorced / widowed apart (no coarser value possible). The calculator
  separates "Getrennt" (with single) from "Verheiratet" and puts "eingetragene Partnerschaft" with married; Daniel is in a
  registered partnership (S3-021). Without `separated` and `registered_partnership` these people could not be mapped
  correctly to the calculator. Both have no fund option (C-04, G-03, G-04).
- **ask_when:** `true` · **required_when:** `true`.

### `pension_civil_status`
- **Kind:** derived · **Type:** enum (portal labels).
- **Compute:** `{'single': 'Single', 'married': 'Married', 'divorced': 'Divorced', 'widowed': 'Widowed', 'registered_partnership': None, 'separated': None}[civil_status]`.
- **Consumers:** `pension_fund` "Civil status" (S2-016, S2-017, S2-018). `None` = cannot be filled → registration held for
  HR (G-03, G-04).
- **Depends on:** `civil_status`.

### `tax_civil_status`
- **Kind:** derived · **Type:** enum (calculator labels).
- **Compute:** `'Verheiratet oder eingetragene Partnerschaft' if civil_status in ('married', 'registered_partnership') else 'Ledig, Geschieden, Getrennt, Verwitwet'`.
- **Consumers:** `zh_source_tax` `civilStatus`, when `source_tax_liable` (S1-005, S1-006, S1-007). Also selects the
  wording of `has_children` and the per-child questions that differ by civil status (S1-023, S1-026, S1-040, S1-052, S1-065).
- **Depends on:** `civil_status`.

### `spouse_date_of_birth`
- **Kind:** question · **Type:** date, `DD.MM.YYYY` (no 1st-of-month rule, S2-024).
- **Consumers:** `pension_fund`: field "Spouse's date of birth", shown and required when Civil status = Married
  (S2-019, S2-020, S2-021, S2-022, S2-023, S2-027; S3-019 "if someone is married"). Divorced / Widowed: not shown in S2
  (G-05), S3-019 limits it to married. Registered partnership: unknown (S3-022, G-03).
- **ask_when (proposed):** `civil_status in ('married', 'registered_partnership')` (D-09; option B drops `registered_partnership`).
- **required_when:** `true`.
- **Label:** "Date of birth of your spouse or registered partner".

---

## Step 5 — tax_status (decides source-tax liability)

Final liability rule after the S3 corrections (C-01, D-01, recommended option A):
liable = lives abroad, **or** (not Swiss **and** no C permit **and not** married to a Swiss / C-permit spouse who lives in Switzerland).
Questions are ordered so that each is asked only when it can still change the result.

### `is_swiss`
- **Kind:** question · **Type:** boolean ("Do you have Swiss citizenship?").
- **Granularity:** Swiss yes/no. No consumer needs the nationality itself: the rule only reads "Swiss passport" (S3-005, S3-010);
  neither the fund (S2) nor the calculator (S1) asks for nationality (D-04).
- **Consumers:** `zh_source_tax` liability gate (S3-003, S3-004, S3-005, S3-023).
- **ask_when (proposed):** `lives_in_switzerland` — for people living abroad nationality "doesn't matter" (S3-037, S3-039; D-01, D-04).
- **required_when:** `true`.

### `has_c_permit`
- **Kind:** question · **Type:** boolean ("Do you have a C permit?").
- **Granularity:** C yes/no; only the C permit changes the rule (S3-023, S3-024, S3-025). Permit type otherwise not needed (D-05).
- **Consumers:** `zh_source_tax` liability gate.
- **ask_when:** `lives_in_switzerland and is_swiss == False` · **required_when:** `true`.

### `spouse_lives_in_switzerland`
- **Kind:** question · **Type:** boolean ("Does your spouse / registered partner live in Switzerland?").
- **Consumers:** `zh_source_tax` liability gate, spouse exception (S3-029, S3-030, S3-031, S3-035).
- **ask_when:** `lives_in_switzerland and is_swiss == False and has_c_permit == False and civil_status in ('married', 'registered_partnership')`
  (registered partnership per D-10).
- **required_when:** `true`. Asked first among the spouse questions: if "no", the exception cannot apply and nationality /
  permit of the spouse are not asked (D-06).

### `spouse_is_swiss`
- **Kind:** question · **Type:** boolean.
- **Granularity:** Swiss yes/no although Anna says "their nationality" (S3-032); the rule only needs Swiss or not (S3-029; D-06).
- **Consumers:** `zh_source_tax` liability gate.
- **ask_when:** `spouse_lives_in_switzerland == True` · **required_when:** `true`.

### `spouse_has_c_permit`
- **Kind:** question · **Type:** boolean.
- **Granularity:** C yes/no although Anna says "their permit if they have one" (S3-033, S3-034); the rule only needs C (S3-029; D-06).
- **Consumers:** `zh_source_tax` liability gate.
- **ask_when:** `spouse_lives_in_switzerland == True and spouse_is_swiss == False` · **required_when:** `true`.

### `source_tax_liable`
- **Kind:** derived · **Type:** boolean.
- **Compute:** `(not lives_in_switzerland) or (is_swiss == False and has_c_permit == False and not (spouse_lives_in_switzerland == True and (spouse_is_swiss == True or spouse_has_c_permit == True)))`.
- **Consumers:** `hr_employer` (who does source tax, S3-002, S3-008) and gate of step 6 (`zh_source_tax`).
- **Caveat:** this is the S3 rule for **who answers** the calculator. The calculator itself may still answer
  "Grundsätzlich keine Quellensteuerpflicht" for Liechtenstein residents (C-02, D-02) and would give a tariff to
  everyone else if it were run, including people S3 exempts (C-03, D-03).
- **Depends on:** `lives_in_switzerland`, `is_swiss`, `has_c_permit`, `spouse_lives_in_switzerland`, `spouse_is_swiss`, `spouse_has_c_permit`.

---

## Step 6 — source_tax (only when `source_tax_liable`)

All items below are read only by `zh_source_tax`. The calculator questions `civilStatus`, `religiousAffiliation`,
`partnerEmployed` and `withChildren` are shown only when `incomeType` = "Erwerbseinkommen" (S1-007, S1-013, S1-016, S1-022);
we fix that value (D-12), so they apply to every liable person.

### `tax_income_type`
- **Kind:** derived · **Type:** constant.
- **Compute:** `'Erwerbseinkommen'`.
- **Consumers:** `zh_source_tax` `incomeType`, the calculator's first question (S1-001, S1-002, S1-003).
- **Why derived:** a new employee is onboarded for a salary (employment income). Replacement income (Ersatzeinkünfte) is
  not part of onboarding (D-12, X-03). Never asked.

### `church_member`
- **Kind:** question · **Type:** boolean ("Are you a member of the Roman Catholic, Christian Catholic or Evangelical Reformed church?").
- **Granularity:** the calculator only distinguishes the group "röm.-kath., christ.-kath., evang.-ref." from "Keine oder andere"
  (S1-011, S1-012). The exact confession is not needed (D-13). Special-category data: asked only of liable people; label
  must explain that it sets the source-tax tariff (Y/N suffix, S1-104).
- **Mapping:** True → "röm.-kath., christ.-kath., evang.-ref.", False → "Keine oder andere".
- **ask_when:** `source_tax_liable` · **required_when:** `true`.

### `spouse_has_income`
- **Kind:** question · **Type:** boolean ("Does your spouse / registered partner work or receive replacement income?").
- **Consumers:** `zh_source_tax` `partnerEmployed` (S1-014, S1-015, S1-016; S3-028); decides tariff letter B vs C (S1-101, S1-102).
- **ask_when:** `source_tax_liable and civil_status in ('married', 'registered_partnership')` · **required_when:** `true`.
- **Mapping:** True → "Ja", False → "Nein".

### `has_children`
- **Kind:** question · **Type:** boolean.
- **Granularity (D-14):** "Do you [or your spouse / registered partner] have biological or adopted children who are minors, or of
  age and in their first education?" Children that are neither give exactly the same result as no children (all 60 crawled
  "weder noch" end states equal the corresponding "withChildren = Nein" result; S1-116, S1-029). So we do not collect them.
- **Consumers:** `zh_source_tax` `withChildren` (S1-020, S1-021, S1-022). Wording: the long variant ("der Person oder der Ehegatten
  bzw. Partner") for `tax_civil_status` married/partnership, the short one otherwise (S1-023; trigger inferred, G-12).
- **Mapping:** True → "Ja", False → "Nein".
- **ask_when:** `source_tax_liable` · **required_when:** `true`.

### `children`
- **Kind:** question · **Type:** list, one entry per qualifying child; maps to the calculator's repeated block
  `child-1`, `child-2`, ... added with "Ein weiteres Kind erfassen" (S1-024).
- **item_fields:** `child_group`, `child_in_same_household`, `child_custody_type`, `child_has_custody`, `child_shared_custody`,
  `child_common_household_other_parent`, `child_alternating_care`, `child_main_financial_contributor`, `child_mainly_supported`.
- **ask_when:** `source_tax_liable and has_children == True` · **required_when:** `true` (at least one entry).
- **Notes:** the block differs by civil status (S1-026); the effect of several children on the tariff was not observed (S1-025, G-09).
  No name or date of birth of the child is needed: the calculator never asks for them.

Per-child item fields (inside a list entry; names refer to the same entry first):

| Item | Type / options (→ calculator label) | ask_when (inside the entry) | Calculator name | Claims |
|---|---|---|---|---|
| `child_group` | enum `minor` → "Minderjährig", `adult_in_first_education` → "Volljährig und in Erstausbildung" ("weder noch" not offered, D-14) | `true` | `child-N__childGroup` | S1-027, S1-028, S1-029 |
| `child_in_same_household` | boolean → "Ja"/"Nein" | `true` | `child-N__childInSameHousehold` | S1-030..033 |
| `child_custody_type` | enum `shared` → "Geteiltes Sorgerecht", `sole` → "Alleiniges Sorgerecht" | `child_group == 'minor' and child_in_same_household == True` | `child-N__parentalCareCustody` | S1-034..036 |
| `child_has_custody` | boolean | `child_group == 'minor' and child_in_same_household == False and tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet'` | `child-N__parentalCare` | S1-037..040 |
| `child_shared_custody` | boolean | `child_group == 'minor' and child_in_same_household == False and tax_civil_status == 'Verheiratet oder eingetragene Partnerschaft'` | `child-N__custody` | S1-049..052 |
| `child_common_household_other_parent` | boolean | `child_in_same_household == True and (child_group == 'adult_in_first_education' or child_custody_type == 'shared')` | `child-N__household` | S1-045..048 |
| `child_alternating_care` | boolean | `child_group == 'minor' and ((child_custody_type == 'shared' and child_common_household_other_parent == False) or child_shared_custody == True or child_has_custody == True)` | `child-N__alternatingCustody` | S1-053..057 |
| `child_main_financial_contributor` | enum `me` → "Quellensteuerpflichtige Person", `other_parent` → "Anderer Elternteil" | `child_alternating_care == True or (child_common_household_other_parent == True and tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet')` | `child-N__mainFinancialContributor` | S1-058..065 |
| `child_mainly_supported` | boolean ("Do you pay more than half of this child's maintenance?") | `child_group == 'adult_in_first_education' and (child_in_same_household == False or child_common_household_other_parent == False)` | `child-N__financiallySupported` | S1-041..044 |

All per-child fields: `required_when: true`. The conditions reproduce the "Shown when" lines of `questions.md` exactly; the
civil-status splits come from S1-040, S1-052, S1-065.

### Cross-border questions (residents of Germany or Liechtenstein)

Derived inputs: `centerOfLife__residenceInSwitzerland` ← `lives_in_switzerland`, `centerOfLife__country` ← `residence_country_group`.
"Anderes Land" gets no further question (S1-098; C-08).

### `daily_return_germany`
- **Kind:** question · **Type:** boolean ("Do you return to your home in Germany every day?").
- **Consumer:** `zh_source_tax` `centerOfLife__dailyReturnToGermany` (S1-066, S1-067, S1-068). Employment wording (no "Ersatzeinkünfte" variant, S1-069).
- **ask_when:** `source_tax_liable and residence_country_group == 'DE'` · **required_when:** `true`.

### `residence_certificate_provided`
- **Kind:** question · **Type:** boolean ("Have you provided a certificate of residence (Ansässigkeitsbescheinigung)?").
- **Consumer:** `zh_source_tax` `centerOfLife__gre1_gre2` (S1-070, S1-071, S1-072); Germany-specific tariff L/M/N/P when "Ja"
  (S1-106, S1-107, S1-111..S1-114). These are the "German forms" Anna could not name (S3-042).
- **ask_when:** `source_tax_liable and residence_country_group == 'DE' and daily_return_germany == True` · **required_when:** `true`.
- **Timing:** the certificate may not exist yet at onboarding (G-10, D-19).

### `daily_return_reasonable`
- **Kind:** question · **Type:** boolean ("Is your daily commute home shorter than 100 km by road?").
- **Consumer:** `zh_source_tax` `centerOfLife__dailyReturnToCountryOfResidenceReasonable` (S1-073..S1-077). Not derivable: no
  workplace address and no distance rule in our data.
- **ask_when:** `source_tax_liable and residence_country_group == 'DE' and daily_return_germany == False` · **required_when:** `true`.

### `proof_non_return_days_over_60`
- **Kind:** question · **Type:** boolean ("Have you provided proof of more than 60 work-related nights away from home this calendar year?").
- **Consumer:** `zh_source_tax` `centerOfLife__gre3` (S1-078..S1-081, S1-109, S1-110; S3-042).
- **ask_when:** `source_tax_liable and residence_country_group == 'DE' and daily_return_reasonable == True` · **required_when:** `true`.
- **Timing:** G-10.

### `daily_return_liechtenstein`
- **Kind:** question · **Type:** boolean.
- **Consumer:** `zh_source_tax` `centerOfLife__dailyReturnToLiechtenstein` (S1-082..S1-085). "Ja" → "Grundsätzlich keine
  Quellensteuerpflicht" (S1-090, C-02).
- **ask_when:** `source_tax_liable and residence_country_group == 'LI'` · **required_when:** `true`.

### `non_return_days_over_45`
- **Kind:** question · **Type:** boolean ("Will you have more than 45 work-related days without returning home this calendar year?").
- **Consumer:** `zh_source_tax` `centerOfLife__moreThanFortyFiveNonReturnDays` (S1-086..S1-089, S1-091, S1-092).
- **ask_when:** `source_tax_liable and residence_country_group == 'LI' and daily_return_liechtenstein == False` · **required_when:** `true`.
- **Timing:** forward-looking for a new hire (G-10).

### `zh_tariff_code` (candidate, depends on D-16)
- **Kind:** derived (only if D-16 option B is chosen).
- **Rule material:** S1-090..S1-128 (letters A/B/C/H, G; Germany L/M/N/P/Q; digit 0/1; suffix Y/N; Liechtenstein no-liability).
- **Consumers:** `hr_employer` / payroll (S3-006: "the one that gives you the tariff code").
- **Recommended (D-16 A):** not built. We hand HR the calculator answers (`outputs/zh_source_tax.md`); the calculator stays the
  authority. Reasons: the letter mappings L/M/N/P/Q are inferred (medium confidence), and two or more children were never
  crawled (S1-025, G-09).

---

## Step 7 — finish

### `bring_permit_reminder`
- **Kind:** notice.
- **Text (interim, wording open, G-11):** "Please bring your Swiss residence or work permit on your first working day."
- **Consumer:** `hr_employer` (S3-027: "remind people to bring their permit. Half of them forget").
- **ask_when (proposed, D-18):** `lives_in_switzerland == False or is_swiss == False` (everyone who is not known to be Swiss).
  People living abroad are not asked their nationality (D-04), so Stefan (Swiss, Konstanz) also sees it; the wording must
  therefore be conditional ("If you hold a Swiss permit, ...").
- **Depends on:** `lives_in_switzerland`, `is_swiss`.

---

## Consumer representations (summary for `outputs/`)

### `pension_fund` — "Register new employee" (S2), all fields required
| Portal field | From | Format |
|---|---|---|
| First name | `first_name` | text |
| Last name | `last_name` | text |
| Date of birth | `date_of_birth` | `DD.MM.YYYY` |
| Canton | `canton` | one of 26 labels; **no value for people abroad (G-01)** |
| Insurance start date | `insurance_start_date` | `DD.MM.YYYY`, always the 1st |
| Civil status | `pension_civil_status` | Single / Married / Divorced / Widowed; **no value for registered partnership, separated (G-03, G-04)** |
| Spouse's date of birth | `spouse_date_of_birth` | `DD.MM.YYYY`, only when Married |

### `zh_source_tax` — calculator answers (S1), only when `source_tax_liable`
`incomeType` ← `tax_income_type`; `civilStatus` ← `tax_civil_status`; `religiousAffiliation` ← `church_member`;
`partnerEmployed` ← `spouse_has_income`; `withChildren` ← `has_children`; `child-N__*` ← `children` entries in order;
`centerOfLife__residenceInSwitzerland` ← `lives_in_switzerland`; `centerOfLife__country` ← `residence_country_group`
(DE → "Deutschland", LI → "Liechtenstein", other → "Anderes Land"); `centerOfLife__dailyReturnToGermany` ← `daily_return_germany`;
`centerOfLife__gre1_gre2` ← `residence_certificate_provided`; `centerOfLife__dailyReturnToCountryOfResidenceReasonable` ←
`daily_return_reasonable`; `centerOfLife__gre3` ← `proof_non_return_days_over_60`; `centerOfLife__dailyReturnToLiechtenstein` ←
`daily_return_liechtenstein`; `centerOfLife__moreThanFortyFiveNonReturnDays` ← `non_return_days_over_45`. Booleans → "Ja"/"Nein".

### `hr_employer`
`first_name`, `last_name`, full address (`address_street`, `address_house_number`, `address_postcode`, `address_town`,
`address_country`), `first_working_day`, `source_tax_liable`, and the calculator answers above for liable people. Flags for
HR: fund values that cannot be filled (G-01, G-03, G-04), Liechtenstein "no liability" results (C-02).

---

## Persona walk-through (proposed rules + calculator)

| Person (source) | Rules applied | Result | Fund | Issues |
|---|---|---|---|---|
| Julia (S3-016) | first working day 15.03 | `insurance_start_date` 01.04 | ok | date moved after entry → G-07 |
| Maria (S3-024) | CH, not Swiss, C permit | not liable; no step 6 | ok (civil status unknown) | calculator would give a tariff if run → C-03; sees permit reminder |
| Tomás (S3-030) | CH (Winterthur), not Swiss, B → `has_c_permit` No, married, spouse lives in CH, spouse Swiss | not liable; `spouse_has_c_permit` not asked | Married + spouse DOB asked | calculator would give C/B tariff if run → C-03 |
| Stefan (S3-039) | address DE (Konstanz) → abroad; nationality not asked | liable ✓; calculator: "Nein", "Deutschland", daily return ... → always a tariff (S1-095) ✓ | canton: no valid value → G-01 | sees permit reminder although Swiss (D-18) |
| Liechtenstein warehouse employee (S3-040) | address LI → abroad | liable per S3; calculator may give "Grundsätzlich keine Quellensteuerpflicht" if she returns daily or has ≤45 non-return days | canton → G-01 | **C-02** |
| Daniel (S3-021) | registered partnership → calculator "Verheiratet oder eingetragene Partnerschaft" | spouse exception applies? → G-06 / D-10 | no option → G-03; partner DOB? → D-09 | |
| Lena Keller (S2-025) | single | — | Single, Zurich, 14.02.1991, 01.05.2026 → first working day between 02.04.2026 and 01.05.2026; no spouse DOB ✓ | |
| Marco Rossi (S2-026, S2-027) | married | — | Married, Bern, spouse DOB 22.11.1987 required ✓ (empty → blocked, S2-027) | canton Bern vs company "mostly here in Zurich" (S3:T-06) → meaning of canton G-02 |
