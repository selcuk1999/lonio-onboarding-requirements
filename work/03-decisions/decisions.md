# Stage 3 — decisions taken by the human

Source: `work/02-model/decisions-proposed.md`. Only `Status: decided` entries are binding for the writer.

# Decisions proposed — for the human (stage 3)

Every product decision the model relies on, including the ones taken implicitly in `concepts.md`.
Nothing here is decided until a human sets `**Status:** decided` in `work/03-decisions/decisions.md`.

### D-01 — Final source-tax liability rule; does "always" override the exceptions for people abroad?
- **Status:** decided
- **Context:** S3 corrects itself (C-01): non-Swiss (S3-003) → except C permit (S3-023) → except spouse Swiss / C permit living here
  (S3-029) → people living abroad always, whatever the passport (S3-036, S3-037).
- **Options:** A) Abroad → always liable (no permit / spouse exception). B) Abroad Swiss are liable, but the C-permit and spouse
  exceptions still apply abroad.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: chose the recommended option, asked individually
- **Reason:** last and explicit statement ("always ... Yes", T-49); asks fewer questions of people abroad.
- **Affects:** `source_tax_liable`, `is_swiss`, `has_c_permit`, `spouse_lives_in_switzerland`, `spouse_is_swiss`, `spouse_has_c_permit`
  (with B, these are also asked when `lives_in_switzerland` is false).
- **Sources:** S3-003, S3-004, S3-023, S3-029, S3-036, S3-037

### D-02 — Liechtenstein: which result HR gets when the calculator says "no liability"
- **Status:** decided
- **Context:** C-02. S3 says the Liechtenstein employee does source tax; S1 gives "Grundsätzlich keine Quellensteuerpflicht" for
  daily returners and for ≤ 45 non-return days.
- **Options:** A) Ask all calculator questions; the calculator result is final and shown to HR with its reservation.
  B) Always treat as liable (no tariff available). C) Block until Anna / the tax office confirms.
- **Recommendation:** A, with confirmation from Anna in parallel.
- **Decision:** option A, with confirmation from Anna in parallel.
- **Decided by:** Selcuk Taskin, 2026-12-05: chose the recommended option, asked individually
- **Reason:** both sources agree the questions are asked; only A produces a usable outcome for every answer.
- **Affects:** `source_tax_liable` (meaning: "must answer the calculator"), `daily_return_liechtenstein`, `non_return_days_over_45`, HR output.
- **Sources:** S3-036, S3-040, S1-090, S1-091, S1-094, S1-096

### D-03 — S3 decides who answers the calculator; nobody else sees it
- **Status:** decided
- **Context:** C-03. The calculator has no liability test for residents; S3 exempts Swiss, C-permit holders and some married people.
- **Options:** A) Step 6 only when `source_tax_liable`. B) Everybody answers the calculator.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** S3-002 (Swiss annoyed by the questionnaire); principle "ask only those affected".
- **Affects:** all step-6 items, `source_tax_liable`.
- **Sources:** S3-002, S3-024, S3-030, S1-094, S1-097

### D-04 — Nationality as "Swiss yes/no", asked only to people living in Switzerland
- **Status:** decided
- **Context:** the rule reads "If you don't have a Swiss passport" (S3-005); no consumer asks for the nationality itself
  (S1 has no nationality question, S2 neither). For people abroad "it doesn't matter what passport you have" (S3-037).
- **Options:** A) `is_swiss` boolean, asked when `lives_in_switzerland`. B) `is_swiss` asked to everyone. C) Full nationality.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** minimal granularity and audience; C is "too fine", B collects data nobody reads (under D-01 A).
- **Affects:** `is_swiss`, `bring_permit_reminder`
- **Sources:** S3-005, S3-010, S3-037, S3-039

### D-05 — Permit as "C permit yes/no", asked only to non-Swiss residents
- **Status:** decided
- **Context:** only the C permit changes liability (S3-023, S3-025). The permit reminder (S3-027) concerns any permit.
- **Options:** A) `has_c_permit` boolean (reminder shown to all non-Swiss). B) Permit type enum (C / other / none) to target the reminder.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** no consumer needs the permit type; a reminder (a notice) does not justify collecting more data.
- **Affects:** `has_c_permit`, `bring_permit_reminder`
- **Sources:** S3-023, S3-024, S3-025, S3-027

### D-06 — Spouse questions: three booleans, residence first
- **Status:** decided
- **Context:** Anna asks for the spouse's "nationality, their permit if they have one, and that they live here" (S3-032..S3-035); the
  rule only needs "Swiss or C permit, and lives here" (S3-029).
- **Options:** A) `spouse_lives_in_switzerland` → `spouse_is_swiss` → `spouse_has_c_permit`, booleans, only for married / partnered
  non-Swiss residents without C permit. B) Spouse nationality and permit type as Anna phrases it.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** coarsest granularity; residence first because "no" ends the check; asked only when the answer can still change liability.
- **Affects:** `spouse_lives_in_switzerland`, `spouse_is_swiss`, `spouse_has_c_permit`, `source_tax_liable`
- **Sources:** S3-029, S3-030, S3-031, S3-032, S3-033, S3-034, S3-035

### D-07 — One home address; residence derived from its country
- **Status:** decided
- **Context:** C-06. HR needs the postal address (S3-008..S3-010); liability and calculator need the main residence (S3-038, S1-008, S1-017).
- **Options:** A) One address = home (main residence) address, also used for post; derive `lives_in_switzerland` and
  `residence_country_group`. B) Home address + optional separate postal address. C) Postal address + separate "Do you live in Switzerland?".
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** ask once; derivation instead of a question.
- **Affects:** address items, `lives_in_switzerland`, `residence_country_group`
- **Sources:** S3-008, S3-009, S3-010, S3-038, S1-008, S1-017

### D-08 — Civil status superset (6 values) and mappings
- **Status:** decided
- **Context:** C-04. Fund: Single / Married / Divorced / Widowed (S2-018). Calculator: two groups including registered partnership and
  separated (S1-006). Daniel (S3-021).
- **Options:** A) single, married, registered_partnership, separated, divorced, widowed. B) Fund's four + registered partnership.
  C) Fund's four only.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: chose the recommended option, asked individually
- **Reason:** the smallest list that maps correctly to both consumers.
- **Affects:** `civil_status`, `pension_civil_status`, `tax_civil_status`, `spouse_date_of_birth`
- **Sources:** S2-018, S1-006, S3-020, S3-021, S3-022

### D-09 — Ask the registered partner's date of birth (provisionally)
- **Status:** decided
- **Context:** G-03. Unknown whether the fund wants the partner's details (S3-022).
- **Options:** A) Ask it for registered partnership too (required). B) Do not ask; chase later if the fund requires it.
- **Recommendation:** A, until the fund answers.
- **Decision:** option A, until the fund answers.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** "ask once" — chasing employees is Anna's main pain (S3-001); one date for very few people.
- **Affects:** `spouse_date_of_birth`
- **Sources:** S3-019, S3-022, S2-020

### D-10 — Apply the spouse exception to registered partners
- **Status:** decided
- **Context:** G-06. S3-029 says "married"; the calculator groups registered partnership with married (S1-006).
- **Options:** A) Yes. B) No (registered partners never benefit from the exception).
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** consistent with the calculator's grouping; otherwise Daniel could be wrongly treated as liable.
- **Affects:** `spouse_lives_in_switzerland`, `spouse_is_swiss`, `spouse_has_c_permit`, `source_tax_liable`
- **Sources:** S3-029, S1-006, S3-021

### D-11 — Insurance start derived; first working day confirmed by the employee
- **Status:** decided
- **Context:** C-05, G-07, G-08. Rule S3-017 (final, supersedes S3-015); portal requires a 1st of month (S2-015).
- **Options:** A) Derive `insurance_start_date`; employee confirms `first_working_day` (pre-filled by HR where available).
  B) Ask both dates. C) HR enters the first working day; employee is not asked.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** S3-014 (employee confirms); one source of truth prevents the Julia error.
- **Affects:** `first_working_day`, `insurance_start_date`
- **Sources:** S3-013, S3-014, S3-015, S3-016, S3-017, S2-012, S2-015

### D-12 — Calculator income type fixed to "Erwerbseinkommen"
- **Status:** decided
- **Context:** the calculator's first question splits employment income from replacement income (S1-001..S1-004). Onboarding is about
  salaried new employees (S3-003, S3-006). With "Erwerbseinkommen" the questions on civil status, confession, partner and children
  are triggered (S1-007, S1-013, S1-016, S1-022).
- **Options:** A) Derived constant, never asked; Ersatzeinkünfte branch excluded. B) Ask the employee.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** a new employee's income from us is a salary; asking would confuse and add nothing.
- **Affects:** `tax_income_type`; excludes the Ersatzeinkünfte wordings (X-03)
- **Sources:** S1-001, S1-002, S1-003, S1-004, S3-006

### D-13 — Confession as one yes/no question
- **Status:** decided
- **Context:** the calculator only distinguishes "röm.-kath., christ.-kath., evang.-ref." from "Keine oder andere" (S1-012); religion
  is special-category data.
- **Options:** A) Boolean "member of one of these three churches", only when liable. B) Exact confession.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** coarsest granularity; B is "too fine".
- **Affects:** `church_member`
- **Sources:** S1-011, S1-012, S1-013, S1-104

### D-14 — Children: only those who are minors or of age in first education
- **Status:** decided
- **Context:** a child in group "weder noch" gives the same result as no child (S1-116; verified on all 60 crawled "weder noch" end states).
- **Options:** A) Ask only about qualifying children; `child_group` without "weder noch". B) Ask about all children as the calculator does.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** no consumer needs data about other children.
- **Affects:** `has_children`, `children`, `child_group`
- **Sources:** S1-020, S1-027, S1-028, S1-029, S1-116

### D-15 — Fund canton: residence canton, asked when living in Switzerland
- **Status:** decided
- **Context:** G-01, G-02. Meaning not stated; no postcode → canton table in any source.
- **Options:** A) Ask `canton` (26 portal values) when `address_country == 'CH'`; people abroad: HR task. B) As A, plus ask people abroad
  "canton where you mainly work". C) Not asked; HR fills the workplace canton.
- **Recommendation:** A until the fund confirms the meaning; switch to C if it is the workplace canton.
- **Decision:** option A until the fund confirms the meaning; switch to C if it is the workplace canton.
- **Decided by:** Selcuk Taskin, 2026-12-05: chose the recommended option, asked individually
- **Reason:** weak evidence for residence (section "Employee"; Marco Rossi = Bern); avoids inventing a derivation table.
- **Affects:** `canton`
- **Sources:** S2-009, S2-010, S2-011, S2-025, S2-026

### D-16 — Do we compute the tariff code?
- **Status:** decided
- **Context:** HR clicks through the calculator today (S3-006). Tariff rules are observed (S1-097..S1-128) but partly inferred, and only
  one child was crawled (S1-025).
- **Options:** A) No: deliver the calculator answers; HR runs the calculator. B) Compute `zh_tariff_code` for 0–1 counted child, otherwise
  "determine in calculator".
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** the calculator stays the authority; avoids shipping inferred tax logic.
- **Affects:** `zh_tariff_code`
- **Sources:** S3-006, S1-025, S1-097, S1-105

### D-17 — Step structure and order
- **Status:** decided
- **Context:** principle "ask the deciding questions first"; S3-002 (know up front who must answer).
- **Options:** A) start → personal → address → family → tax_status → source_tax → finish (concepts.md). B) Tax status before family
  (then the spouse questions need civil status asked inside step 5).
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** address decides residence, civil status decides spouse checks and the calculator branch; both precede the liability
  check, which precedes the calculator questions.
- **Affects:** all items (`step`, `order`)
- **Sources:** S3-002, S3-013, S1-007, S1-016, S1-019

### D-18 — Who sees the permit reminder, and where
- **Status:** decided
- **Context:** S3-027; G-11. Nationality is not asked to people abroad (D-04).
- **Options:** A) Show at the end to everyone not known to be Swiss (`not lives_in_switzerland or is_swiss == False`), with conditional
  wording. B) Show only to non-Swiss residents (people abroad miss it). C) Show to everyone.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** reaches every possible permit holder without asking extra data.
- **Affects:** `bring_permit_reminder`
- **Sources:** S3-027

### D-19 — Cross-border questions whose facts are not known yet
- **Status:** decided
- **Context:** G-10 (certificates, non-return days in the calendar year).
- **Options:** A) Ask "provided / expected" now; "not yet" → "Nein"; HR updates later. B) Skip these and let HR complete them later.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05: accepted the recommendation (batch of 15, reviewed as a list)
- **Reason:** the calculator needs an answer to produce a result; HR keeps control of updates.
- **Affects:** `residence_certificate_provided`, `proof_non_return_days_over_60`, `non_return_days_over_45`
- **Sources:** S1-070, S1-078, S1-086, S3-042

### D-20 — Scope boundary: the platform provides access, saving and the HR view
- **Status:** decided
- **Context:** Stage-5 cold-build review (reports/cold-build.md, B-1): no source says how employees reach the form, how they resume it, or how HR receives results.
- **Options:** A) The package specifies the questionnaire and the data handed to each consumer; invitation, login, save/resume and the HR view are Lonio platform capabilities, described here only as an interface. B) Specify a minimal shell here.
- **Recommendation:** A.
- **Decision:** option A. Add an explicit interface section: inputs from HR (e.g. planned first working day, employee e-mail), outputs (payload per consumer + HR task list), and list the shell as out of scope.
- **Decided by:** Selcuk Taskin, 2026-12-05, asked individually
- **Affects:** process.md, outputs/hr_employer.md, out-of-scope.md, README.md
- **Sources:** reports/cold-build.md B-1; S3:T-03, S3:T-04

### D-21 — Edits after submission
- **Status:** decided
- **Context:** S3:T-24, S3:T-26 (the first working day "moves more often than you'd think"; Julia: the fund kept a wrong date). reports/cold-build.md B-2.
- **Options:** A) Employee can edit any answer until the day before the first working day; every edit re-runs the same show/required logic; every change in a consumer payload creates an HR task "update <consumer>" showing old → new value. B) Only the first working day editable. C) Locked, HR handles changes.
- **Recommendation:** A.
- **Decision:** option A.
- **Decided by:** Selcuk Taskin, 2026-12-05, asked individually
- **Affects:** process.md, first_working_day, insurance_start_date, outputs/hr_employer.md, OQ on changes after submission
- **Sources:** S3:T-24, S3:T-26, S3:T-28

### D-22 — Registered partner's date of birth: accepted over-ask (confirms D-09)
- **Status:** decided
- **Context:** reports/privacy-review.md: spouse_date_of_birth is OVER-ASKED for registered partners (portal shows the field only for Married, S2:P-05; Anna does not know what the fund wants, S3:T-36).
- **Options:** A) Keep asking provisionally, documented as a known exception until the fund answers. B) Narrow to married only.
- **Recommendation:** A.
- **Decision:** option A. The privacy report records it as an accepted exception tied to the open question on registered partnerships.
- **Decided by:** Selcuk Taskin, 2026-12-05, asked individually
- **Affects:** spouse_date_of_birth
- **Sources:** S2:P-05.spouse_s_date_of_birth, S3:T-34, S3:T-36

### Note on D-14 evidence
The premise of D-14 ("a child who is neither a minor nor an adult in first education gives the same result as no child") is now verified deterministically by `pipeline/checks/verify_d14.py` over the crawl: 60 of 60 such end states give the same result as the twin end state without children, 0 differ. Cite `sources/S1-zh-calculator/leaves.md` for individual end states.
