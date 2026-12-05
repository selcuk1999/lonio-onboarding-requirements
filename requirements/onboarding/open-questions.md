# Open questions — onboarding

What is not known yet. Each entry has an **interim behaviour** that is specified in the items and outputs and
can be built now. Resolving a question later is a contained change (the **Affects** line lists what changes).
Origin: the gaps `G-nn` in `work/02-model/gaps.md` that no decision closes, plus points left open by a decision.
Gaps closed by a decision are not repeated here: G-06 (D-10), G-08 (D-11), G-10 (D-19). G-07 is mostly closed by
D-21; what remains is OQ-06.

None of these blocks the build or blocks an employee from submitting the form.

### OQ-01 — Pension fund "Canton" for employees living abroad
- **Status:** open
- **Context:** "Canton" is required in the fund portal and offers only the 26 Swiss cantons (S2:P-01.canton,
  S2:P-02.canton, S2:P-06.canton). Some employees live across the border: Stefan in Konstanz and the warehouse
  employee in Liechtenstein (S3:T-48). If the field means canton of residence, they have no valid value (G-01).
- **Question for:** Pensionskasse Muster (via HR): which canton is expected for residents abroad?
- **Interim behaviour:** the employee is not asked anything extra. `canton` is asked only when
  `lives_in_switzerland` (D-15). For people abroad the pension mapping `S2:P-01.canton` is not produced
  (`when: lives_in_switzerland`) and HR gets the task `HR:task_pension_canton` to clarify with the fund before
  registering.
- **Affects:** `canton`, `outputs/pension_fund.md` (S2:P-01.canton), `outputs/hr_employer.md` (HR:task_pension_canton)
- **Sources:** S2:P-01.canton, S2:P-02.canton, S2:P-06.canton, S3:T-48, D-15

### OQ-02 — Meaning of the fund's "Canton": residence or workplace?
- **Status:** open
- **Context:** the label is just "Canton", in section "Employee" (S2:P-01.canton, S2:P-01.section_employee). Lena
  Keller has Zurich and Marco Rossi Bern (S2:P-04.canton, S2:P-05.canton) while Muster AG is "mostly here in
  Zurich" (S3:T-06): a weak hint towards residence. No source states it (G-02).
- **Question for:** Pensionskasse Muster.
- **Interim behaviour:** treat it as the canton of residence and ask `canton` ("In which canton do you live?")
  when the home address is in Switzerland (D-15). If the fund answers "workplace canton", remove the question and
  let HR fill the canton (D-15 says so).
- **Affects:** `canton`, `outputs/pension_fund.md`
- **Sources:** S2:P-01.canton, S2:P-01.section_employee, S2:P-04.canton, S2:P-05.canton, S3:T-06, D-15

### OQ-03 — Registered partnership in the pension portal; partner details (Daniel)
- **Status:** open
- **Context:** "Civil status" is required with only Single / Married / Divorced / Widowed (S2:P-03.civil_status,
  S2:P-06.civil_status). Daniel in finance is in a registered partnership; Anna does not know "what the fund's
  screen does in that case, or if they want the partner's details too" (S3:T-34, S3:T-36) (G-03).
- **Question for:** Pensionskasse Muster.
- **Interim behaviour:** the partner's date of birth is asked (`spouse_date_of_birth`, D-09), so nobody is chased
  later; this is an accepted over-ask until the fund answers (D-22). `pension_civil_status` is empty, the pension mapping `S2:P-01.civil_status` is not produced, and HR gets
  `HR:task_pension_civil_status` plus `HR:partner_date_of_birth`. We never guess "Married".
- **Affects:** `civil_status`, `pension_civil_status`, `spouse_date_of_birth`, `outputs/pension_fund.md`, `outputs/hr_employer.md`
- **Sources:** S2:P-03.civil_status, S2:P-06.civil_status, S3:T-34, S3:T-36, D-08, D-09, D-22

### OQ-04 — "Separated" has no pension option
- **Status:** open
- **Context:** the calculator distinguishes separated ("Getrennt", grouped with single, S1:civilStatus); the fund
  list has no such value (S2:P-03.civil_status). Which fund value applies, and whether the fund then wants the
  spouse's date of birth, is unknown (G-04).
- **Question for:** Pensionskasse Muster.
- **Interim behaviour:** `pension_civil_status` empty → `S2:P-01.civil_status` not mapped → HR task
  `HR:task_pension_civil_status`. The spouse's date of birth is not asked for separated people (S3:T-32 ties it to
  married). If the fund answers "Married + spouse's date of birth", the `ask_when` of `spouse_date_of_birth` and two
  mappings change.
- **Affects:** `pension_civil_status`, `spouse_date_of_birth`, `outputs/pension_fund.md`, `outputs/hr_employer.md`
- **Sources:** S1:civilStatus, S2:P-03.civil_status, S3:T-32, D-08

### OQ-05 — Spouse's date of birth for Divorced / Widowed
- **Status:** open (low risk)
- **Context:** the portal shows the field for Married and not for Single or no selection (S2:P-04, S2:P-05,
  S2:P-07); Divorced and Widowed were never selected in a screenshot (G-05). Anna: "if someone is married, they
  want the date of birth of the husband or wife" (S3:T-32).
- **Interim behaviour:** not asked for divorced or widowed employees; `S2:P-05.spouse_s_date_of_birth` is mapped
  only for `married`.
- **Affects:** `spouse_date_of_birth`, `outputs/pension_fund.md`
- **Sources:** S2:P-04, S2:P-05.spouse_s_date_of_birth, S2:P-07.spouse_s_date_of_birth, S3:T-32

### OQ-06 — Changes after the edit window has closed, and changes HR wants to make itself
- **Status:** open (narrowed by D-21)
- **Context:** the first working day "moves more often than you'd think" (S3:T-24); Julia's change was not passed
  on and the fund had a wrong insurance start (S3:T-26) (G-07). D-21 now decides the main case: the employee can
  edit any answer until the day before the first working day, the same show / required logic re-runs, and every
  change in a consumer payload creates an HR task "Update <consumer>" with old → new values (`process.md`,
  "Changes after submission"). Still open: what happens to a change that comes on or after the first working day
  (including a form first submitted on or after that day), and whether HR may change answers itself.
- **Question for:** HR (Anna) / product owner.
- **Interim behaviour:** from the first working day on, the employee's submitted answers are read-only in the
  form; the form offers no HR edit. A later change reaches HR outside this product, as today (S3:T-04), and HR
  updates the consumers by hand. A general change-of-data process is a later process, not onboarding.
- **Affects:** `process.md` (Changes after submission), `first_working_day`
- **Sources:** S3:T-04, S3:T-24, S3:T-26, S3:T-28, D-11, D-21

### OQ-07 — Two or more children: effect on the tariff not observed
- **Status:** open
- **Context:** the calculator crawl only reached end states with one child (S1:withChildren,
  S1:child-N__childGroup) (G-09). It matters only if we computed the tariff ourselves, which we do not (D-16).
- **Interim behaviour:** collect the per-child answers for every qualifying child; the zh_source_tax output lists
  them as `child-1__...`, `child-2__...` in list order; HR enters all of them in the calculator ("Ein weiteres Kind
  erfassen") and records its result (D-16). No requirement or scenario states the result for two or more children
  (scenario `edge_two_children_single` checks the answers only).
- **Affects:** `children`, `outputs/zh_source_tax.md`, `scenarios.yaml`
- **Sources:** S1:withChildren, S1:child-N__childGroup, D-16

### OQ-08 — Final wording of the permit reminder
- **Status:** open
- **Context:** Anna: "remind people to bring their permit. Half of them forget" (S3:T-42); Leo: "We can look at the
  wording later" (S3:T-43) (G-11). Who has a permit is not defined.
- **Interim behaviour:** show the notice `bring_permit_reminder` with the text "If you hold a Swiss residence or
  work permit, please bring it on your first working day." on the final page, to everyone not known to be Swiss
  (D-18). HR may replace the text later; only the `label` changes.
- **Affects:** `bring_permit_reminder`
- **Sources:** S3:T-42, S3:T-43, D-18

### OQ-09 — Which wording of the calculator's children question is shown
- **Status:** open (no effect on answers; wording observed)
- **Context:** `withChildren` has two wordings (S1:withChildren). `questions.md` does not name the trigger (G-12),
  but the crawled states show it: after civilStatus = "Verheiratet oder eingetragene Partnerschaft" the calculator
  asks "Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?" (S1:node:8); after "Ledig,
  Geschieden, Getrennt, Verwitwet" it asks "Leibliche oder adoptierte Kinder der Person?" (S1:node:9). The option
  labels are the same ("Ja" / "Nein"). Still not stated by any source: whether the long wording means the spouse's
  own children must be counted.
- **Interim behaviour:** our `children` help text includes the spouse's / partner's children for employees who
  are married or in a registered partnership (matching the long wording they get); the hand-over names the wording
  per civil-status group (`outputs/zh_source_tax.md`, `question_de_variants`).
- **Affects:** `children`, `has_children`, `outputs/zh_source_tax.md`
- **Sources:** S1:withChildren, S1:node:8, S1:node:9

### OQ-10 — How the pension registration reaches the fund
- **Status:** open
- **Context:** HR registers each employee by hand in the employer portal "Register new employee"
  (S2:P-01.breadcrumb); what happens after "Register", and whether an interface exists, is not shown (G-13).
  How HR sees the payload is the platform's job (D-20, X-06).
- **Interim behaviour:** the `pension_fund` payload holds exactly the portal's fields, labels and formats
  (`DD.MM.YYYY`, option labels), in portal order, for HR to enter by hand (`outputs/pension_fund.md`).
- **Affects:** `outputs/pension_fund.md`
- **Sources:** S2:P-01.breadcrumb, S2:P-01.register, S3:T-04, S3:T-22, D-20

### OQ-11 — Liechtenstein residents: confirm the "no liability" result with Anna
- **Status:** open
- **Context:** Anna says the Liechtenstein warehouse employee does source tax (S3:T-48); the calculator returns
  "Grundsätzlich keine Quellensteuerpflicht" for Liechtenstein residents who return daily or have at most 45
  non-return days (S1:leaf:125, S1:leaf:216), and a tariff otherwise (e.g. "Tarif: A0N", S1:leaf:217). Every
  Liechtenstein result, tariff or not, carries the second line "Unter Vorbehalt des Doppelbesteuerungsabkommens"
  (S1:leaf:125, S1:leaf:210, S1:leaf:217). D-02 takes the calculator result as final "with confirmation from
  Anna in parallel".
- **Question for:** Anna (HR) / the tax office.
- **Interim behaviour:** ask all Liechtenstein calculator questions; the calculator result is final; HR sees
  `HR:liechtenstein_result_note` with the double-taxation reservation (D-02). The data collected does not change
  whatever the answer.
- **Affects:** `daily_return_liechtenstein`, `non_return_days_over_45`, `outputs/hr_employer.md`
- **Sources:** S3:T-48, S1:leaf:125, S1:leaf:210, S1:leaf:216, S1:leaf:217, S1:centerOfLife__dailyReturnToLiechtenstein, D-02

### OQ-12 — Addresses without a house number
- **Status:** open (low risk)
- **Context:** HR wants "Street, number, postcode, town, country" and "it has to be complete" (S3:T-14). Addresses
  without a house number are not covered by any source.
- **Interim behaviour:** `address_house_number` stays required; the help text tells employees without a house
  number to enter "-". HR prints it as given.
- **Affects:** `address_house_number`
- **Sources:** S3:T-14, S3:T-16

### OQ-13 — What happens to the stored answer of a question that becomes hidden
- **Status:** open (low risk)
- **Context:** a question that is not shown has the value `None` in every expression and is never part of a
  payload (SPEC_FORMAT §3; every mapping reads the current values). Whether the draft that the platform saves
  (D-20) keeps the earlier answer, e.g. to restore it if the employee changes their mind, is not stated by any
  source or decision.
- **Interim behaviour:** discard the stored answer as soon as the question becomes hidden (for a list entry, its
  hidden per-child answers; removing a child removes all its answers). This keeps no data that no consumer reads.
- **Affects:** `process.md` (Questionnaire logic), all questions with a conditional `ask_when`
- **Sources:** D-20, D-21
