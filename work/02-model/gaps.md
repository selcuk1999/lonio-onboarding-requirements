# Gaps — what a builder needs that no source answers

Each gap: why it matters, who is affected, a proposed interim behaviour (buildable now).

### G-01 — Fund "Canton" for people living abroad
- **Why it matters:** "Canton" is mandatory in the fund portal and the list holds only the 26 Swiss cantons (S2-009, S2-010, S2-011).
  If it means canton of residence (G-02), there is no valid value for someone living in Germany or Liechtenstein, and the
  registration is blocked (principle "not too little").
- **Affected:** Stefan (Konstanz, S3-039), the warehouse employee in Liechtenstein (S3-040), every cross-border employee
  (Anna: "We have a few who live across the border", S3:T-48).
- **Interim behaviour:** do not ask the employee anything extra. `canton` is not asked when `address_country != 'CH'`; the pension
  output for this person is marked "Canton: to be clarified with Pensionskasse Muster" and HR is shown a task before registering.
  Alternative if the human prefers (D-15 B): ask "In which canton do you mainly work?" to people abroad.
- **Question for the fund / HR:** which canton does Pensionskasse Muster expect for residents abroad (workplace canton? Zurich?).

### G-02 — Meaning of the fund's "Canton" (residence or workplace)
- **Why it matters:** decides whether the employee must be asked at all. If it is the workplace canton, HR knows it and asking the
  employee is over-asking; if it is the residence canton, we must ask (or derive) it.
- **Evidence:** label "Canton" in section "Employee" next to name and date of birth (S2-009). Lena Keller → Zurich, Marco Rossi → Bern
  (S2-025, S2-026), while Muster AG is "mostly here in Zurich" (S3:T-06): weak hint towards residence. No source states it.
- **Interim behaviour:** treat it as canton of residence; ask `canton` when the address is in Switzerland (D-15).

### G-03 — Registered partnership has no fund option; partner details unknown (Daniel)
- **Why it matters:** "Civil status" is mandatory with only Single / Married / Divorced / Widowed (S2-017, S2-018). Anna does not know
  what the screen does for Daniel, nor whether the fund wants the partner's date of birth (S3-021, S3-022).
- **Affected:** Daniel (finance) and any future employee in a registered partnership.
- **Interim behaviour:** ask the partner's date of birth (D-09) so that the employee is not chased later; set `pension_civil_status`
  to empty and mark the fund registration "civil status to be clarified with the fund" for HR. Do not guess "Married".

### G-04 — "Separated" has no fund option
- **Why it matters:** the calculator distinguishes separated ("Getrennt", grouped with single, S1-006); the fund list has no such value
  (S2-018). Which fund value a separated person gets, and whether the fund then wants the spouse's date of birth, is unknown.
- **Affected:** any separated employee (no named example).
- **Interim behaviour:** `pension_civil_status` empty → HR clarifies with the fund before registering. Spouse's date of birth is not
  asked (S3-019 and S2-020 tie it to "married" only). If the fund later answers "Married + spouse DOB", one item condition changes.

### G-05 — Spouse's date of birth for Divorced / Widowed not shown
- **Why it matters:** S2 shows the field only for Married and not for Single or no selection; Divorced and Widowed were never selected
  in a screenshot (S2-020, S2-021, S2-022; screens.md observation 9).
- **Evidence that narrows it:** Anna: "if someone is married, they want the date of birth of the husband or wife" (S3-019).
- **Interim behaviour:** not asked for divorced or widowed. Low risk: S3 is explicit.

### G-06 — Does the spouse exception apply to registered partners?
- **Why it matters:** Anna's exception is "married to someone Swiss, or to someone with a C permit" (S3-029); registered partnership is
  not mentioned. The calculator treats both alike ("Verheiratet oder eingetragene Partnerschaft", S1-006).
- **Affected:** Daniel if he is non-Swiss, lives in Switzerland and has no C permit (nationality not given, S3-021).
- **Interim behaviour:** apply the exception to registered partners as well (D-10); the three spouse questions are then also asked to them.

### G-07 — First working day changes after submission (Julia)
- **Why it matters:** the date "moves more often than you'd think" (S3-014); Julia's change was not forwarded and the fund had a wrong
  insurance start (S3-016). Nothing says how a change after submission reaches HR and the fund.
- **Interim behaviour:** the employee (and HR) can edit `first_working_day` until that day; any change recomputes `insurance_start_date`
  and raises an HR task "update the fund registration" showing old and new insurance start. A full change process belongs to a later
  process (e.g. "change of data"), not to onboarding.

### G-08 — Where the first working day comes from
- **Why it matters:** Anna "asks them to confirm it" (S3-014), which implies HR already has a date. Whether HR pre-fills it is not stated.
- **Interim behaviour:** if HR provides a planned date when inviting the employee, show it pre-filled and ask the employee to confirm or
  correct it; otherwise the employee enters it. Either way the stored answer is the confirmed date (D-11).

### G-09 — Two or more children: effect on the tariff not observed
- **Why it matters:** the crawl reached only one child (S1-025); the tariff digit for several children is unknown. It matters only if we
  compute the tariff ourselves (D-16 B).
- **Interim behaviour:** collect the per-child answers for every qualifying child (the calculator takes them as child-1, child-2, ...);
  HR determines the tariff in the calculator (D-16 A).

### G-10 — Cross-border facts a new hire may not know yet at onboarding
- **Why it matters:** the calculator asks whether a certificate of residence has been provided (S1-070), whether proof of more than 60
  non-return days has been provided (S1-078) and whether there are more than 45 non-return days "im Kalenderjahr" (S1-086). A new hire
  may not have the document yet and cannot know the days in advance. Anna cannot name the German forms (S3-042).
- **Affected:** Stefan (Germany), the Liechtenstein warehouse employee, every cross-border employee.
- **Interim behaviour:** ask the questions as "already provided / expected this year" and map "not yet" to "Nein" (D-19); HR re-runs the
  calculator when the document arrives. We do not collect the documents themselves (no source asks for an upload).

### G-11 — Wording and audience of the permit reminder
- **Why it matters:** Anna wants the form to "remind people to bring their permit" (S3-027); Leo: "We can look at the wording later"
  (S3:T-43). Who has a permit is not defined (S3-034 note).
- **Interim behaviour:** show "If you hold a Swiss residence or work permit, please bring it on your first working day." to everyone
  not known to be Swiss (D-18); final wording by HR.

### G-12 — Which wording of the children question is shown when
- **Why it matters:** `withChildren` has two wordings ("... der Person oder der Ehegatten bzw. Partner?" and "... der Person?"); the
  trigger is not in the crawl output (S1-023).
- **Interim behaviour:** long wording (including the spouse's / partner's children) when `tax_civil_status` is
  "Verheiratet oder eingetragene Partnerschaft", short wording otherwise.

### G-13 — How the fund registration is handed over
- **Why it matters:** today HR registers each employee by hand in the employer portal ("Register new employee", S2-001); what happens
  after "Register", and whether an interface exists, is not shown (screens.md observation 22).
- **Interim behaviour:** produce, per employee, a fund registration sheet with exactly the portal's fields, labels and formats
  (`DD.MM.YYYY`, option labels), plus the open flags (G-01, G-03, G-04), for HR to enter.
