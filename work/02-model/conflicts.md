# Conflicts — where sources (or statements within one source) disagree or do not fit together

Each entry: the claims on each side (with quotes), the options, the recommendation and its consequence.
Recommendations are proposals; the human decides in `decisions-proposed.md`.

### C-01 — Who must answer the source-tax questions (S3 corrects itself four times)
- **Statements, in order:**
  1. S3-003 (T-10): "All the non-Swiss employees. Simple as that. If you don't have a Swiss passport, you do source tax." and
     S3-004 (implied): Swiss never do it.
  2. S3-023 (T-38, supersedes S3-003): "No, that's actually not right. ... So, not the people with a C permit." Example Maria (S3-024).
     Anna then says the list is complete: "I think so" (T-40).
  3. S3-029 (T-44, supersedes S3-023 as an added exception): "If you're married to someone Swiss, or to someone with a C permit,
     and that person lives here, then you don't do source tax either." Example Tomás (S3-030).
  4. S3-036 / S3-037 (T-48, T-49, supersedes S3-004): "Those people do source tax because they work here and they don't live here.
     And there it doesn't matter what passport you have" — Leo: "So someone living abroad and working here always does it?" — "Yes."
     Example Stefan (Swiss, Konstanz, S3-039).
- **Final statement:** the chain ends with T-48/T-49. Statements 2 and 3 were exceptions to the "non-Swiss" rule; statement 4
  adds a case and replaces "Swiss never" (S3-004).
- **Open point:** does "always" (T-49) also override the C-permit and spouse exceptions for people living abroad? T-48 only says
  nationality does not matter; T-49 says "always".
- **Options:** A) "always" overrides: anyone living abroad is liable, regardless of passport, permit or spouse.
  B) "always" only adds the Swiss-abroad case: a non-Swiss person abroad with a C permit, or married to a Swiss / C-permit spouse
  living in Switzerland, is still exempt.
- **Recommendation:** A. It is the literal last statement ("always", confirmed with "Yes"), and the spouse exception itself is
  framed around living here (T-44 Tomás "they live in Winterthur").
- **Consequence:** final rule `source_tax_liable = not lives_in_switzerland or (not Swiss and no C permit and not spouse exception)`.
  Nationality, permit and spouse questions are asked only to people living in Switzerland (step 5 skipped for people abroad).
  With B, `is_swiss`, `has_c_permit` and the spouse questions must also be asked to people abroad. → D-01.

### C-02 — Liechtenstein residents: "always do source tax" (S3) vs "Grundsätzlich keine Quellensteuerpflicht" (S1)
- **Side S3:** S3-036 "someone living abroad and working here always does it? ... Yes." S3-040: "there's a woman in the warehouse
  who lives in Liechtenstein. Those people do source tax".
- **Side S1:** S1-090: Liechtenstein resident with daily return → "Grundsätzlich keine Quellensteuerpflicht (Unter Vorbehalt des
  Doppelbesteuerungsabkommens)" (leaf:121, 125, 171, 198). S1-091: no daily return and not more than 45 non-return days → same
  (leaf:211, 216, 297). S1-093: same for Ersatzeinkünfte. S1-094: this result is reached **only** by Liechtenstein residents.
  S1-096: every Liechtenstein result carries the double-taxation reservation.
- **Walk-through:** the warehouse employee lives in Liechtenstein. If she returns home daily (typical for a commuter) the
  calculator says she is in principle **not** liable, which contradicts Anna. Only "no daily return and more than 45 non-return
  days" gives her a tariff (S1-092). Stefan (Germany) is not affected: Germany always gives a tariff (S1-095).
- **Options:** A) We ask her every calculator question (both sources agree she must answer them); the calculator's result is final;
  when it says "Grundsätzlich keine Quellensteuerpflicht", HR is shown that result with the reservation and decides.
  B) Anna's rule wins: she is always treated as liable — but the calculator then gives no tariff, so payroll has no tariff to apply.
  C) Ask Anna / the tax office to confirm before building.
- **Recommendation:** A, and confirm with Anna (C) in parallel. The data we collect is identical under A and B (she answers all
  Liechtenstein questions); only the result handed to HR differs. → D-02.
- **Consequence:** `source_tax_liable` (S3 gate) stays true for all residents abroad; the final tax outcome for Liechtenstein
  residents can be "no liability". HR output must show the calculator result, not only "liable".

### C-03 — The calculator taxes everyone it is run for; S3 exempts Swiss, C-permit holders and some spouses
- **Side S1:** the calculator has no nationality, permit or spouse-nationality question (S1 question catalogue). For Swiss residents
  every answer combination gives a tariff (S1-097); "no liability" exists only for Liechtenstein (S1-094).
- **Side S3:** Maria (Portuguese, C permit, S3-024) and Tomás (Brazilian, B permit, Swiss wife, Winterthur, S3-030) "don't do source
  tax"; Swiss residents do not (S3-004, S3-008).
- **Walk-through:** if Maria were run through the calculator she would get e.g. "Tarif: A0N"; Tomás would get "C0x"/"B0x" — results that
  contradict S3. The two sources answer different questions: S3 decides **who** is liable, S1 decides **which tariff**.
- **Options:** A) S3 is the liability gate; the calculator is only filled for liable people. B) Everyone answers the calculator
  (today's practice that annoys Swiss employees, S3-002).
- **Recommendation:** A. **Consequence:** step 6 is shown only when `source_tax_liable`; Maria, Tomás and Swiss residents see no
  calculator question. → D-03.

### C-04 — Civil status: three different lists (fund 4 values, calculator 2 groups, Daniel in a registered partnership)
- **Fund (S2-018):** exactly Single, Married, Divorced, Widowed. Anna's memory (S3-020, low confidence: "Single, married, divorced,
  I think widowed") is confirmed by the screenshot; S2 is final for the list.
- **Calculator (S1-006):** "Verheiratet oder eingetragene Partnerschaft" · "Ledig, Geschieden, Getrennt, Verwitwet" — includes
  registered partnership and separated ("Getrennt"), which the fund list lacks.
- **S3-021 / S3-022:** Daniel is in a registered partnership; "I honestly don't know what the fund's screen does in that case, or if
  they want the partner's details too." S2 does not answer it: the dropdown shows all options and none fits (S2-018).
- **Options:** A) Ask a superset of six values (single, married, registered partnership, separated, divorced, widowed) and map to
  each consumer; values without a fund option are a gap. B) Ask the fund's four values plus registered partnership; separated
  people choose "married" (wrong for the calculator, which groups separated with single). C) Ask the fund's four only (Daniel cannot answer).
- **Recommendation:** A. It is the smallest list that maps correctly to both consumers.
- **Consequence:** `pension_civil_status` is empty for registered partnership and separated → fund registration held for HR
  (G-03, G-04). → D-08.

### C-05 — Insurance start date: portal input (S2) vs rule from the first working day (S3), and S3's own correction
- **S2-012..S2-015:** "Insurance start date" is a required input, `DD.MM.YYYY`, "Must be the 1st of a month."
- **S3-015 (T-26):** "insurance starts on the first of the following month" — superseded by **S3-017 (T-28):** "Unless somebody
  starts exactly on the first, of course, then it's just that day." S3-017 is final (later, explicit correction).
- **Fit check:** the rule always yields a 1st, as the portal requires. Julia: 15 March → 1 April (S3-016) ✓. Lena Keller 01.05.2026
  and Marco Rossi 01.06.2026 (S2-025, S2-026) are 1sts and consistent with a first working day in the preceding month (or on that 1st).
- **Options:** A) Derive the insurance start date from the first working day (never ask it). B) Ask both.
- **Recommendation:** A. **Consequence:** no employee question about insurance; one source of truth, which prevents Julia's error
  as long as changes to the first working day flow through (G-07). → D-11.

### C-06 — One address for three purposes: postal address (S3) vs main residence (S1) vs "live here" (S3)
- **S3-008..S3-010:** HR wants the full postal address "the way you would write it on an envelope" because "we post a lot of documents".
- **S1-008:** the calculator asks "Hauptwohnsitz in der Schweiz?" (main residence). **S3-036, S3-038:** liability depends on whether people
  "live here".
- **Fit problem:** a postal address may differ from the main residence (e.g. a c/o or weekly address). If we derive residence from the
  postal address, such a person could get the wrong liability and calculator branch.
- **Options:** A) Ask one address, labelled as the home address (main residence), used for post as well; derive residence from its
  country. B) Ask the home address and a separate optional postal address. C) Ask the postal address and a separate "Do you live in
  Switzerland?" question.
- **Recommendation:** A. No source asks for a separate postal address; asking one address and deriving keeps "ask once".
- **Consequence:** `lives_in_switzerland` and `residence_country_group` are derived from `address_country`. → D-07.

### C-07 — Photo: requested, then withdrawn (S3)
- **S3-011 (T-18):** "Could the form ask for a photo?" — superseded by **S3-012 (T-20, T-21):** "Forget the photo for the moment,
  we'll talk about it next year." / "Okay, no photo."
- **Final:** S3-012 (later, explicit). **Recommendation:** no photo item; record as excluded (X-01), deferred to next year.

### C-08 — "People abroad get more questions" (S3) vs only Germany and Liechtenstein do (S1)
- **S3-041 (T-50):** "with them the calculator gets much more complicated, there are more questions."
- **S1-098:** residents of "Anderes Land" get no further question and the same tariff as a Swiss resident; only Germany (S1-066..S1-081)
  and Liechtenstein (S1-082..S1-089) add questions.
- **Fit:** not a contradiction of rules but of scope: Anna's examples (Konstanz, Liechtenstein) are exactly the two countries with extra
  questions. **Recommendation:** follow the calculator; a resident of e.g. France answers no cross-border question.
  **Consequence:** `residence_country_group` = `other` → no extra questions.
