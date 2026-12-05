---
id: pension_fund
consumer: pension_fund
source: S2
applies_when: 'true'
mappings:
- target: S2:P-01.first_name
  value: first_name
  required: true
  sources: ['S2:P-01.first_name', 'S2:P-06.first_name']
- target: S2:P-01.last_name
  value: last_name
  required: true
  sources: ['S2:P-01.last_name', 'S2:P-06.last_name']
- target: S2:P-01.date_of_birth
  value: format_date(date_of_birth)
  required: true
  sources: ['S2:P-01.date_of_birth', 'S2:P-03.date_of_birth', 'S2:P-06.date_of_birth']
- target: S2:P-01.canton
  value: canton
  when: lives_in_switzerland
  required: true
  sources: ['S2:P-01.canton', 'S2:P-02.canton', 'S2:P-06.canton', D-15]
- target: S2:P-01.insurance_start_date
  value: format_date(insurance_start_date)
  required: true
  sources: ['S2:P-01.insurance_start_date', 'S2:P-06.insurance_start_date', 'S3:T-26', 'S3:T-28', D-11]
- target: S2:P-01.civil_status
  value: pension_civil_status
  when: civil_status in ('single', 'married', 'divorced', 'widowed')
  required: true
  sources: ['S2:P-03.civil_status', 'S2:P-06.civil_status', D-08]
- target: S2:P-05.spouse_s_date_of_birth
  value: format_date(spouse_date_of_birth)
  when: civil_status == 'married'
  required: true
  sources: ['S2:P-05.spouse_s_date_of_birth', 'S2:P-07.spouse_s_date_of_birth', 'S3:T-32']
---

## Purpose
Pensionskasse Muster is Muster AG's pension fund. Today HR registers every new employee by hand in the
employer portal, page "Register new employee" (S2:P-01.breadcrumb, S2:P-01.form_title; S3:T-22). This file
says exactly which value goes into each portal field. Every portal field is required (red `*`,
"Fields marked * are required.", S2:P-01.footer_note; error texts S2:P-06, S2:P-07).

Hand-over (D-20, OQ-10): on every confirmation of the form the product hands the platform this payload, in
portal order (First name, Last name, Date of birth, Canton, Insurance start date, Civil status, Spouse's date of
birth), with the values computed here. HR copies them into the portal. The HR tasks that concern the
registration are in the HR task list (`outputs/hr_employer.md`). Applies to every employee
(`applies_when: true`).

## Mapping notes
| Portal field (label) | Value | When mapped | Format |
|---|---|---|---|
| First name | `first_name` | always | text as entered |
| Last name | `last_name` | always | text as entered |
| Date of birth | `date_of_birth` | always | `DD.MM.YYYY` via `format_date()` |
| Canton | `canton` | employee lives in Switzerland | one of the 26 portal labels, spelled as in the portal (S2:P-02.canton) |
| Insurance start date | `insurance_start_date` | always | `DD.MM.YYYY`, always the 1st of a month (S2:P-01.insurance_start_date) |
| Civil status | `pension_civil_status` | civil status is single, married, divorced or widowed | exactly `Single`, `Married`, `Divorced`, `Widowed` (S2:P-03.civil_status) |
| Spouse's date of birth | `spouse_date_of_birth` | civil status is married | `DD.MM.YYYY` (S2:P-05.spouse_s_date_of_birth) |

- **Canton for people living abroad** is not mapped: the list holds only Swiss cantons and its meaning is
  unclear (OQ-01, OQ-02). HR gets `HR:task_pension_canton` and must clarify with the fund before registering.
- **Civil status registered partnership or separated** is not mapped: the portal has no such option (OQ-03,
  OQ-04). HR gets `HR:task_pension_civil_status`; for registered partners the partner's date of birth is in
  `HR:partner_date_of_birth`. Never enter "Married" by guess.
- The portal shows "Spouse's date of birth" only for Married (S2:P-05 vs S2:P-04); it is therefore mapped only
  for `married`. Whether it appears for Divorced / Widowed is not shown (OQ-05); we do not collect it for them.
- The payload is recomputed on every confirmed change (D-21); if it differs from the last confirmed version, HR
  gets the task "Update <pension fund registration>" with each changed field as old → new (e.g. a moved first
  working day changes `insurance_start_date`, S3:T-26).
- Examples: Lena Keller → Lena / Keller / 14.02.1991 / Zurich / 01.05.2026 / Single (S2:P-04);
  Marco Rossi → Marco / Rossi / 03.09.1985 / Bern / 01.06.2026 / Married / 22.11.1987 (S2:P-05).
