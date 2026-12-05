---
id: hr_employer
consumer: hr_employer
source: S3
applies_when: 'true'
mappings:
- target: HR:first_name
  value: first_name
  required: true
  sources: ['S3:T-13', 'S3:T-14']
- target: HR:last_name
  value: last_name
  required: true
  sources: ['S3:T-13', 'S3:T-14']
- target: HR:address_street
  value: address_street
  required: true
  sources: ['S3:T-14', 'S3:T-16']
- target: HR:address_house_number
  value: address_house_number
  required: true
  sources: ['S3:T-14']
- target: HR:address_postcode
  value: address_postcode
  required: true
  sources: ['S3:T-14']
- target: HR:address_town
  value: address_town
  required: true
  sources: ['S3:T-14']
- target: HR:address_country
  value: address_country
  required: true
  sources: ['S3:T-14']
- target: HR:first_working_day
  value: format_date(first_working_day)
  required: true
  sources: ['S3:T-24', D-11]
- target: HR:source_tax_liable
  value: '''Yes'' if source_tax_liable else ''No'''
  required: true
  sources: ['S3:T-08', 'S3:T-10', 'S3:T-38', 'S3:T-44', 'S3:T-48', D-01, D-03]
- target: HR:source_tax_reason
  value: '''Lives abroad: always liable'' if not lives_in_switzerland else (''Swiss citizen'' if is_swiss else (''C permit'' if has_c_permit else (''Spouse or registered partner lives in Switzerland and is Swiss or has a C permit'' if (spouse_lives_in_switzerland == True and (spouse_is_swiss == True or spouse_has_c_permit == True)) else ''Not Swiss, no C permit, no spouse exception'')))'
  required: true
  sources: ['S3:T-10', 'S3:T-38', 'S3:T-44', 'S3:T-48', D-01, D-10]
- target: HR:source_tax_next_step
  value: '''Run the Zurich source-tax calculator with the answers in outputs/zh_source_tax and record the result line it shows (tariff code or no liability)'''
  when: source_tax_liable
  required: true
  sources: ['S3:T-12', D-16]
- target: HR:liechtenstein_result_note
  value: '''Lives in Liechtenstein: every calculator result for Liechtenstein carries the reservation Unter Vorbehalt des Doppelbesteuerungsabkommens, and the result may be Grundsätzlich keine Quellensteuerpflicht. That result is final for now (D-02); confirmation is pending (OQ-11).'''
  when: residence_country_group == 'LI'
  required: true
  sources: ['S1:centerOfLife__dailyReturnToLiechtenstein', 'S1:leaf:125', 'S1:leaf:210', 'S1:leaf:217', 'S3:T-48', D-02]
- target: HR:task_cross_border_followup
  value: '''Source tax was determined with documents not yet provided or with an estimate of non-return days: re-run the Zurich calculator when the document arrives or the number of non-return days changes (D-19).'''
  when: residence_certificate_provided == False or proof_non_return_days_over_60 == False or non_return_days_over_45 != None
  required: true
  sources: ['S1:centerOfLife__gre1_gre2', 'S1:centerOfLife__gre3', 'S1:centerOfLife__moreThanFortyFiveNonReturnDays', 'S3:T-50', D-19]
- target: HR:task_pension_canton
  value: '''Employee lives abroad: the pension fund field Canton cannot be filled from the form. Clarify with Pensionskasse Muster which canton to enter before registering (OQ-01).'''
  when: not lives_in_switzerland
  required: true
  sources: ['S2:P-02.canton', 'S3:T-48', D-15]
- target: HR:task_pension_civil_status
  value: '''Civil status '' + {''registered_partnership'': ''registered partnership'', ''separated'': ''separated''}[civil_status] + '' has no option in the pension fund portal: clarify with Pensionskasse Muster before registering (OQ-03, OQ-04).'''
  when: civil_status in ('registered_partnership', 'separated')
  required: true
  sources: ['S2:P-03.civil_status', 'S3:T-34', 'S3:T-36', D-08]
- target: HR:partner_date_of_birth
  value: format_date(spouse_date_of_birth)
  when: civil_status == 'registered_partnership'
  required: true
  sources: ['S3:T-36', D-09]
---

## Purpose
The consumer is HR at Muster AG (Anna). HR posts documents to employees (S3:T-14), registers them with the
pension fund (S3:T-22) and runs the Zurich source-tax calculator for those who are liable (S3:T-08, S3:T-12).
Today HR collects all of this by Word, Excel and email and types it into the portals by hand (S3:T-04); the form
replaces the collecting, not HR's own steps.

Hand-over (D-20): on every confirmation of the form (first submission and every later change, D-21) the
product hands the platform the `hr_employer` payload below (target → value), together with the `pension_fund`
and, for liable employees, the `zh_source_tax` payloads and the **HR task list**: every `HR:task_...` value that
applies, plus the "Update <consumer>" tasks of D-21. How HR sees the payloads and ticks tasks off is the
platform's (X-06; `process.md`, "Interface with the Lonio platform"). Applies to every employee.

## Mapping notes
| HR value | Content | When |
|---|---|---|
| `HR:first_name`, `HR:last_name` | name | always |
| `HR:address_street` ... `HR:address_country` | postal address = home address (D-07); country as ISO code, display the country name | always |
| `HR:first_working_day` | `DD.MM.YYYY` | always |
| `HR:source_tax_liable` | "Yes" / "No" | always |
| `HR:source_tax_reason` | which part of the rule decided it (lives abroad / Swiss / C permit / spouse exception / none applies) — replaces Anna's manual check (S3:T-44) | always |
| `HR:source_tax_next_step` | run the calculator with `outputs/zh_source_tax` (D-16) | liable |
| `HR:liechtenstein_result_note` | every Liechtenstein result carries the double-taxation reservation; it may be "Grundsätzlich keine Quellensteuerpflicht" (D-02, OQ-11) | lives in Liechtenstein |
| `HR:task_cross_border_followup` | re-run the calculator when a document arrives or days change (D-19) | a certificate / proof answered "No", or a Liechtenstein estimate of non-return days was given |
| `HR:task_pension_canton` | fund canton to clarify (OQ-01) | lives abroad |
| `HR:task_pension_civil_status` | fund civil status to clarify (OQ-03, OQ-04) | registered partnership or separated |
| `HR:partner_date_of_birth` | `DD.MM.YYYY`, for the fund if it asks (D-09) | registered partnership |

- **Changes after submission (D-21):** every confirmed change recomputes all payloads. For every consumer whose
  payload differs from the last confirmed version, HR gets one task "Update <consumer>" listing each changed
  target as `<target>: <old> → <new>` (e.g. `S2:P-01.insurance_start_date: 01.03.2026 → 01.04.2026` after a
  first-working-day change from an assumed earlier date, S3:T-26). The exact rules are in `process.md`, "Changes after submission".
- **Tasks that concern the pension fund registration:** `HR:task_pension_canton`, `HR:task_pension_civil_status`,
  the value `HR:partner_date_of_birth`, and "Update <pension fund registration>" tasks.
- **Permit reminder:** `notices/bring_permit_reminder` is shown to the employee because HR asked for it
  (S3:T-42); it produces no value in this payload.
- Source tax "liable" means "must answer the calculator" (D-03); the tax result itself comes from the calculator.
