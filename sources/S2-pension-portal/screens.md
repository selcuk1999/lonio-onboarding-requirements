# S2 — Pension portal screenshots: transcription

Source: `sources/raw/S2-pension-portal/01.png` … `07.png` (7 screenshots, file-name order).
Neutral record of what is visible. No interpretation.

Conventions used in the tables:
- `(empty)` = control visible with no value; `—` = no such text for this row.
- `Please select (grey placeholder)` = the grey text shown inside a closed dropdown with no selection.
- `* (red)` = red asterisk after the label.
- Page-level texts (header, breadcrumb, headings, banners, footer) are listed in the same table with Control = `static text` or `banner`.

---

## P-01 — Register new employee form, empty, nothing selected

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-01.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-01.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-01.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-01.form_title | Register new employee | static text | — | — | — | — |
| P-01.section_employee | Employee | static text | — | — | — | — |
| P-01.first_name | First name | text input | * (red) | (empty) | — | — |
| P-01.last_name | Last name | text input | * (red) | (empty) | — | — |
| P-01.date_of_birth | Date of birth | text input | * (red) | (empty) | DD.MM.YYYY | — |
| P-01.canton | Canton | dropdown (closed) | * (red) | Please select (grey placeholder) | — | — |
| P-01.section_insurance | Insurance | static text | — | — | — | — |
| P-01.insurance_start_date | Insurance start date | text input | * (red) | (empty) | DD.MM.YYYY. Must be the 1st of a month. | — |
| P-01.civil_status | Civil status | dropdown (closed) | * (red) | Please select (grey placeholder) | — | — |
| P-01.cancel | Cancel | button | — | — | — | — |
| P-01.register | Register | button | — | — | — | — |
| P-01.footer_note | Fields marked * are required. | static text | — (the `*` in the text is red) | — | — | — |

## P-02 — Same empty form with the Canton dropdown open

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-02.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-02.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-02.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-02.form_title | Register new employee | static text | — | — | — | — |
| P-02.section_employee | Employee | static text | — | — | — | — |
| P-02.first_name | First name | text input | * (red) | (empty) | — | — |
| P-02.last_name | Last name | text input | * (red) | (empty) | — | — |
| P-02.date_of_birth | Date of birth | text input | * (red) | (empty) | DD.MM.YYYY | — |
| P-02.canton | Canton | dropdown (open) | * (red) | Please select (grey placeholder) | — | — |
| P-02.section_insurance | Insurance | static text | — | — | — | — |
| P-02.insurance_start_date | Insurance start date | text input | * (red) | not visible (covered by open Canton list) | not visible (covered by open Canton list) | — |
| P-02.civil_status | Civil status | dropdown (closed) | * (red) | not visible (covered by open Canton list) | — | — |
| P-02.cancel | Cancel | button | — | — | — | — |
| P-02.register | Register | button | — | — | — | — |
| P-02.footer_note | Fields marked * are required. | static text | — | — | — | — |

Open dropdown `P-02.canton` — options in displayed order (count: **26**; the placeholder "Please select" is shown in the closed field above the list and is not one of the list entries):

1. Aargau
2. Appenzell Ausserrhoden
3. Appenzell Innerrhoden
4. Basel-Landschaft
5. Basel-Stadt
6. Bern
7. Fribourg
8. Geneva
9. Glarus
10. Graubünden
11. Jura
12. Lucerne
13. Neuchâtel
14. Nidwalden
15. Obwalden
16. Schaffhausen
17. Schwyz
18. Solothurn
19. St. Gallen
20. Thurgau
21. Ticino
22. Uri
23. Valais
24. Vaud
25. Zug
26. Zurich

## P-03 — Form filled for Lena Keller, Civil status dropdown open

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-03.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-03.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-03.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-03.form_title | Register new employee | static text | — | — | — | — |
| P-03.section_employee | Employee | static text | — | — | — | — |
| P-03.first_name | First name | text input | * (red) | Lena | — | — |
| P-03.last_name | Last name | text input | * (red) | Keller | — | — |
| P-03.date_of_birth | Date of birth | text input | * (red) | 14.02.1991 | DD.MM.YYYY | — |
| P-03.canton | Canton | dropdown (closed) | * (red) | Zurich | — | — |
| P-03.section_insurance | Insurance | static text | — | — | — | — |
| P-03.insurance_start_date | Insurance start date | text input | * (red) | 01.05.2026 | DD.MM.YYYY. Must be the 1st of a month. | — |
| P-03.civil_status | Civil status | dropdown (open) | * (red) | Please select (grey placeholder) | — | — |
| P-03.cancel | Cancel | button | — | — | — | — |
| P-03.register | Register | button | — | — | — | — |
| P-03.footer_note | Fields marked * are required. | static text | — | — | — | — |

Open dropdown `P-03.civil_status` — options in displayed order (count: **4**; "Please select" is shown in the closed field above the list and is not one of the list entries):

1. Single
2. Married
3. Divorced
4. Widowed

## P-04 — Form filled for Lena Keller, Civil status = Single

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-04.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-04.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-04.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-04.form_title | Register new employee | static text | — | — | — | — |
| P-04.section_employee | Employee | static text | — | — | — | — |
| P-04.first_name | First name | text input | * (red) | Lena | — | — |
| P-04.last_name | Last name | text input | * (red) | Keller | — | — |
| P-04.date_of_birth | Date of birth | text input | * (red) | 14.02.1991 | DD.MM.YYYY | — |
| P-04.canton | Canton | dropdown (closed) | * (red) | Zurich | — | — |
| P-04.section_insurance | Insurance | static text | — | — | — | — |
| P-04.insurance_start_date | Insurance start date | text input | * (red) | 01.05.2026 | DD.MM.YYYY. Must be the 1st of a month. | — |
| P-04.civil_status | Civil status | dropdown (closed) | * (red) | Single | — | — |
| P-04.cancel | Cancel | button | — | — | — | — |
| P-04.register | Register | button | — | — | — | — |
| P-04.footer_note | Fields marked * are required. | static text | — | — | — | — |

## P-05 — Form filled for Marco Rossi, Civil status = Married, extra field Spouse's date of birth shown and filled

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-05.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-05.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-05.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-05.form_title | Register new employee | static text | — | — | — | — |
| P-05.section_employee | Employee | static text | — | — | — | — |
| P-05.first_name | First name | text input | * (red) | Marco | — | — |
| P-05.last_name | Last name | text input | * (red) | Rossi | — | — |
| P-05.date_of_birth | Date of birth | text input | * (red) | 03.09.1985 | DD.MM.YYYY | — |
| P-05.canton | Canton | dropdown (closed) | * (red) | Bern | — | — |
| P-05.section_insurance | Insurance | static text | — | — | — | — |
| P-05.insurance_start_date | Insurance start date | text input | * (red) | 01.06.2026 | DD.MM.YYYY. Must be the 1st of a month. | — |
| P-05.civil_status | Civil status | dropdown (closed) | * (red) | Married | — | — |
| P-05.spouse_s_date_of_birth | Spouse's date of birth | text input | * (red) | 22.11.1987 | DD.MM.YYYY | — |
| P-05.cancel | Cancel | button | — | — | — | — |
| P-05.register | Register | button | — | — | — | — |
| P-05.footer_note | Fields marked * are required. | static text | — | — | — | — |

## P-06 — Empty form in error state: banner at top, every field highlighted with a "… is required." message

All six input controls are shown with a red border and light red/pink fill.

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-06.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-06.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-06.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-06.form_title | Register new employee | static text | — | — | — | — |
| P-06.error_banner | Please correct the highlighted fields. | banner | — | — | — | Please correct the highlighted fields. |
| P-06.section_employee | Employee | static text | — | — | — | — |
| P-06.first_name | First name | text input | * (red) | (empty) | — | First name is required. |
| P-06.last_name | Last name | text input | * (red) | (empty) | — | Last name is required. |
| P-06.date_of_birth | Date of birth | text input | * (red) | (empty) | DD.MM.YYYY | Date of birth is required. |
| P-06.canton | Canton | dropdown (closed) | * (red) | Please select (grey placeholder) | — | Canton is required. |
| P-06.section_insurance | Insurance | static text | — | — | — | — |
| P-06.insurance_start_date | Insurance start date | text input | * (red) | (empty) | DD.MM.YYYY. Must be the 1st of a month. | Insurance start date is required. |
| P-06.civil_status | Civil status | dropdown (closed) | * (red) | Please select (grey placeholder) | — | Civil status is required. |
| P-06.cancel | Cancel | button | — | — | — | — |
| P-06.register | Register | button | — | — | — | — |
| P-06.footer_note | Fields marked * are required. | static text | — | — | — | — |

Layout note: where a field has both hint and error, the hint line is shown first and the red error line below it (Date of birth, Insurance start date).

## P-07 — Marco Rossi, Civil status = Married, Spouse's date of birth empty and in error state; no top banner

Only Spouse's date of birth is shown with a red border and light red/pink fill.

| Ref | Label (verbatim) | Control | Required marker | Value shown | Hint text (verbatim) | Error text (verbatim) |
|---|---|---|---|---|---|---|
| P-07.portal_name | Pensionskasse Muster | static text | — | — | — | — |
| P-07.top_navigation | Employer portal · Muster AG · Log out | static text | — | — | — | — |
| P-07.breadcrumb | Home > Insured persons > Register new employee | static text | — | — | — | — |
| P-07.form_title | Register new employee | static text | — | — | — | — |
| P-07.section_employee | Employee | static text | — | — | — | — |
| P-07.first_name | First name | text input | * (red) | Marco | — | — |
| P-07.last_name | Last name | text input | * (red) | Rossi | — | — |
| P-07.date_of_birth | Date of birth | text input | * (red) | 03.09.1985 | DD.MM.YYYY | — |
| P-07.canton | Canton | dropdown (closed) | * (red) | Bern | — | — |
| P-07.section_insurance | Insurance | static text | — | — | — | — |
| P-07.insurance_start_date | Insurance start date | text input | * (red) | 01.06.2026 | DD.MM.YYYY. Must be the 1st of a month. | — |
| P-07.civil_status | Civil status | dropdown (closed) | * (red) | Married | — | — |
| P-07.spouse_s_date_of_birth | Spouse's date of birth | text input | * (red) | (empty) | DD.MM.YYYY | Spouse's date of birth is required. |
| P-07.cancel | Cancel | button | — | — | — | — |
| P-07.register | Register | button | — | — | — | — |
| P-07.footer_note | Fields marked * are required. | static text | — | — | — | — |

---

## Observations across screenshots

1. **observed** — All seven screenshots show the same page: header "Pensionskasse Muster", "Employer portal · Muster AG · Log out", breadcrumb "Home > Insured persons > Register new employee", form title "Register new employee", footer "Fields marked * are required." (P-01 to P-07).
2. **observed** — The form has two sections, "Employee" (First name, Last name, Date of birth, Canton) and "Insurance" (Insurance start date, Civil status, and in P-05/P-07 Spouse's date of birth) (P-01 to P-07).
3. **observed** — Every field label shown on any screenshot carries a red `*` required marker; no field without a marker is shown (P-01 to P-07).
4. **observed** — Canton dropdown lists 26 options, ending with "Zurich"; the list is in alphabetical order of the displayed names (P-02).
5. **observed** — Civil status dropdown lists 4 options: Single, Married, Divorced, Widowed (P-03).
6. **observed** — "Please select" appears as grey text in closed dropdowns with no selection and is not among the open-list entries (P-01, P-02, P-03, P-06).
7. **observed** — Spouse's date of birth is present when Civil status = Married (P-05, P-07) and absent when Civil status = Single (P-04) or when Civil status shows "Please select" (P-01, P-03, P-06).
8. **inferred** — Spouse's date of birth is shown depending on the Civil status value: it appears with Married and not with Single or no selection (P-04 vs P-05; P-06 vs P-07).
9. **not shown** — Whether Spouse's date of birth appears for Civil status = Divorced or Widowed; no screenshot shows either value selected.
10. **observed** — Spouse's date of birth is placed directly below Civil status inside the "Insurance" section, carries a red `*`, and its hint is "DD.MM.YYYY" (without the "Must be the 1st of a month." sentence) (P-05, P-07).
11. **observed** — When Spouse's date of birth is added, the buttons and footer move down; the rest of the form is unchanged (P-04 vs P-05).
12. **observed** — Hint texts: Date of birth and Spouse's date of birth show "DD.MM.YYYY"; Insurance start date shows "DD.MM.YYYY. Must be the 1st of a month."; First name, Last name, Canton, Civil status show no hint (P-01, P-05).
13. **observed** — All date values shown use the DD.MM.YYYY pattern (14.02.1991, 01.05.2026, 03.09.1985, 01.06.2026, 22.11.1987) and both Insurance start date values shown are the 1st of a month (01.05.2026, 01.06.2026) (P-03, P-04, P-05, P-07).
14. **observed** — Error messages appear in red beneath the affected control, below any hint text, following the wording "<Label> is required." (P-06, P-07).
15. **observed** — Controls in error are shown with a red border and light red/pink fill; hint texts remain visible in the error state (P-06, P-07).
16. **observed** — The banner "Please correct the highlighted fields." is shown at the top of the form in P-06 (six errors) but not in P-07 (one error on Spouse's date of birth).
17. **not shown** — The reason the banner is present in P-06 and absent in P-07.
18. **not shown** — The user action that produced the error states in P-06 and P-07 (e.g. a click on Register is not depicted).
19. **observed** — P-07 shows the same values as P-05 (Marco, Rossi, 03.09.1985, Bern, 01.06.2026, Married) except that Spouse's date of birth is empty (P-05 vs P-07).
20. **observed** — P-03 and P-04 show the same values (Lena, Keller, 14.02.1991, Zurich, 01.05.2026) and differ only in the Civil status state (open list vs Single) (P-03 vs P-04).
21. **not shown** — Any error other than "… is required.": no screenshot shows an error for a wrongly formatted date, for an Insurance start date that is not the 1st of a month, or for any other content check.
22. **not shown** — What happens after a successful Register, and what Cancel or Log out do.

<!-- verified: second pass done -->
