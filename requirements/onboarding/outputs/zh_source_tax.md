---
id: zh_source_tax
consumer: zh_source_tax
source: S1
applies_when: source_tax_liable
mappings:
- target: S1:incomeType
  value: tax_income_type
  sources: ['S1:incomeType', D-12]
  required: true
  question_de: 'Für welche Einkünfte möchten Sie den Quellensteuertarif ermitteln?'
  section_de: '(top, no section)'
  options_de: ['Erwerbseinkommen', 'Ersatzeinkünfte']
  note: 'Always "Erwerbseinkommen" (D-12); the Ersatzeinkünfte branch is never reached (X-03).'
- target: S1:civilStatus
  value: tax_civil_status
  sources: ['S1:civilStatus', D-08]
  required: true
  question_de: 'Zivilstand'
  section_de: 'Angaben zur quellensteuerpflichtigen Person'
  options_de: ['Verheiratet oder eingetragene Partnerschaft', 'Ledig, Geschieden, Getrennt, Verwitwet']
- target: S1:religiousAffiliation
  value: '''röm.-kath., christ.-kath., evang.-ref.'' if church_member else ''Keine oder andere'''
  sources: ['S1:religiousAffiliation', D-13]
  required: true
  question_de: 'Konfession'
  section_de: 'Angaben zur quellensteuerpflichtigen Person'
  options_de: ['röm.-kath., christ.-kath., evang.-ref.', 'Keine oder andere']
- target: S1:partnerEmployed
  value: '''Ja'' if spouse_has_income else ''Nein'''
  when: civil_status in ('married', 'registered_partnership')
  sources: ['S1:partnerEmployed']
  required: true
  question_de: 'Ist der Ehegatte / eingetragene Partner erwerbstätig oder bezieht er/sie Ersatzeinkünfte?'
  section_de: 'Angaben zur quellensteuerpflichtigen Person'
  options_de: ['Ja', 'Nein']
- target: S1:withChildren
  value: '''Ja'' if has_children else ''Nein'''
  sources: ['S1:withChildren', D-14]
  required: true
  question_de: 'Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?'
  question_de_variants:
  - {when: "tax_civil_status == 'Verheiratet oder eingetragene Partnerschaft'", text: 'Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?', seen_at: 'S1:node:8'}
  - {when: "tax_civil_status == 'Ledig, Geschieden, Getrennt, Verwitwet'", text: 'Leibliche oder adoptierte Kinder der Person?', seen_at: 'S1:node:9'}
  note: 'question_de is the wording the catalogue lists first; the calculator shows the variant of the employee''s civil-status group (question_de_variants, OQ-09). The options are the same.'
  section_de: 'Angaben zur quellensteuerpflichtigen Person'
  options_de: ['Ja', 'Nein']
- target: S1:child-N__childGroup
  for_each: children
  value: '{''minor'': ''Minderjährig'', ''adult_in_first_education'': ''Volljährig und in Erstausbildung''}[child_group]'
  sources: ['S1:child-N__childGroup', D-14]
  required: true
  question_de: 'Kind minderjährig oder volljährig und in Erstausbildung?'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Minderjährig', 'Volljährig und in Erstausbildung', 'weder noch']
  note: 'The third option "weder noch" is never produced: such children are not collected (D-14).'
- target: S1:child-N__childInSameHousehold
  for_each: children
  value: '''Ja'' if child_in_same_household else ''Nein'''
  sources: ['S1:child-N__childInSameHousehold']
  required: true
  question_de: 'Wohnsitz des Kindes im selben Haushalt?'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Ja', 'Nein']
- target: S1:child-N__parentalCareCustody
  for_each: children
  value: '{''shared'': ''Geteiltes Sorgerecht'', ''sole'': ''Alleiniges Sorgerecht''}[child_custody_type]'
  when: child_custody_type != None
  sources: ['S1:child-N__parentalCareCustody']
  required: true
  question_de: 'Elterliche Sorge'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Geteiltes Sorgerecht', 'Alleiniges Sorgerecht']
  note: 'Two calculator questions have the text "Elterliche Sorge": this one (child-N__parentalCareCustody) has the options "Geteiltes Sorgerecht" / "Alleiniges Sorgerecht" and is asked for a minor child in the same household; the other one (child-N__parentalCare) has "Ja" / "Nein". "Geteiltes Sorgerecht" is an option label here AND the question text of child-N__custody.'
- target: S1:child-N__parentalCare
  for_each: children
  value: '''Ja'' if child_has_custody else ''Nein'''
  when: child_has_custody != None
  sources: ['S1:child-N__parentalCare']
  required: true
  question_de: 'Elterliche Sorge'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Ja', 'Nein']
  note: 'Two calculator questions have the text "Elterliche Sorge": this one (child-N__parentalCare) has the options "Ja" / "Nein" and is asked for a minor child outside the household when civilStatus = "Ledig, Geschieden, Getrennt, Verwitwet"; the other one (child-N__parentalCareCustody) has "Geteiltes Sorgerecht" / "Alleiniges Sorgerecht".'
- target: S1:child-N__custody
  for_each: children
  value: '''Ja'' if child_shared_custody else ''Nein'''
  when: child_shared_custody != None
  sources: ['S1:child-N__custody']
  required: true
  question_de: 'Geteiltes Sorgerecht'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Ja', 'Nein']
  note: 'The question text "Geteiltes Sorgerecht" (child-N__custody, options "Ja" / "Nein", asked for a minor child outside the household when civilStatus = "Verheiratet oder eingetragene Partnerschaft") is identical to an option label of child-N__parentalCareCustody. Identify it by its options Ja / Nein.'
- target: S1:child-N__household
  for_each: children
  value: '''Ja'' if child_common_household_other_parent else ''Nein'''
  when: child_common_household_other_parent != None
  sources: ['S1:child-N__household']
  required: true
  question_de: 'Gemeinsamer Haushalt mit dem anderen Elternteil?'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Ja', 'Nein']
- target: S1:child-N__alternatingCustody
  for_each: children
  value: '''Ja'' if child_alternating_care else ''Nein'''
  when: child_alternating_care != None
  sources: ['S1:child-N__alternatingCustody']
  required: true
  question_de: 'Alternierende Obhut?'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Ja', 'Nein']
- target: S1:child-N__mainFinancialContributor
  for_each: children
  value: '{''me'': ''Quellensteuerpflichtige Person'', ''other_parent'': ''Anderer Elternteil''}[child_main_financial_contributor]'
  when: child_main_financial_contributor != None
  sources: ['S1:child-N__mainFinancialContributor']
  required: true
  question_de: 'Wer leistet den grösseren finanziellen Beitrag an den Unterhalt des Kindes?'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Quellensteuerpflichtige Person', 'Anderer Elternteil']
- target: S1:child-N__financiallySupported
  for_each: children
  value: '''Ja'' if child_mainly_supported else ''Nein'''
  when: child_mainly_supported != None
  sources: ['S1:child-N__financiallySupported']
  required: true
  question_de: 'Wird zur Hauptsache (mehr als 50%) für den Kindsunterhalt aufgekommen?'
  section_de: 'Angaben zu den Kindern'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__residenceInSwitzerland
  value: '''Ja'' if lives_in_switzerland else ''Nein'''
  sources: ['S1:centerOfLife__residenceInSwitzerland', D-07]
  required: true
  question_de: 'Hauptwohnsitz in der Schweiz?'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__country
  value: '{''DE'': ''Deutschland'', ''LI'': ''Liechtenstein'', ''other'': ''Anderes Land''}[residence_country_group]'
  when: not lives_in_switzerland
  sources: ['S1:centerOfLife__country', D-07]
  required: true
  question_de: 'Wohnsitzstaat'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Deutschland', 'Liechtenstein', 'Anderes Land']
- target: S1:centerOfLife__dailyReturnToGermany
  value: '''Ja'' if daily_return_germany else ''Nein'''
  when: residence_country_group == 'DE'
  sources: ['S1:centerOfLife__dailyReturnToGermany']
  required: true
  question_de: 'Tägliche Rückkehr an den Hauptwohnsitz in Deutschland?'
  question_de_note: 'Erwerbseinkommen wording, seen at S1:node:62. The calculator also has the wording "Tägliche Rückkehr an den Hauptwohnsitz in Deutschland während oder vor Bezug der Ersatzeinkünfte?", seen only on the Ersatzeinkünfte branch (S1:node:11), which is never reached (D-12, X-03).'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__gre1_gre2
  value: '''Ja'' if residence_certificate_provided else ''Nein'''
  when: daily_return_germany == True
  sources: ['S1:centerOfLife__gre1_gre2', D-19]
  required: true
  question_de: 'Ansässigkeitsbescheinigung beigebracht?'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable
  value: '''Ja'' if daily_return_reasonable else ''Nein'''
  when: daily_return_germany == False
  sources: ['S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable']
  required: true
  question_de: 'Tägliche Rückkehr grundsätzlich zumutbar (weniger als 100km Fahrdistanz)?'
  question_de_note: 'Erwerbseinkommen wording, seen at S1:node:116. The calculator also has the wording "Tägliche Rückkehr grundsätzlich zumutbar während oder vor Bezug der Ersatzeinkünfte (weniger als 100km Fahrdistanz)?", seen only on the Ersatzeinkünfte branch (S1:node:26), which is never reached (D-12, X-03).'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__gre3
  value: '''Ja'' if proof_non_return_days_over_60 else ''Nein'''
  when: daily_return_reasonable == True
  sources: ['S1:centerOfLife__gre3', D-19]
  required: true
  question_de: 'Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht?'
  question_de_note: 'Erwerbseinkommen wording, seen at S1:node:202. The calculator also has the wording "Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht während oder vor Bezug der Ersatzeinkünfte?", seen only on the Ersatzeinkünfte branch (S1:node:53), which is never reached (D-12, X-03).'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__dailyReturnToLiechtenstein
  value: '''Ja'' if daily_return_liechtenstein else ''Nein'''
  when: residence_country_group == 'LI'
  sources: ['S1:centerOfLife__dailyReturnToLiechtenstein', D-02]
  required: true
  question_de: 'Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein?'
  question_de_note: 'Erwerbseinkommen wording, seen at S1:node:65. The calculator also has the wording "Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein während oder vor Bezug der Ersatzeinkünfte?", seen only on the Ersatzeinkünfte branch (S1:node:16), which is never reached (D-12, X-03).'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
- target: S1:centerOfLife__moreThanFortyFiveNonReturnDays
  value: '''Ja'' if non_return_days_over_45 else ''Nein'''
  when: daily_return_liechtenstein == False
  sources: ['S1:centerOfLife__moreThanFortyFiveNonReturnDays', D-19]
  required: true
  question_de: 'Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr?'
  question_de_note: 'Erwerbseinkommen wording, seen at S1:node:122. The calculator also has the wording "Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr während oder vor Bezug der Ersatzeinkünfte?", seen only on the Ersatzeinkünfte branch (S1:node:34), which is never reached (D-12, X-03).'
  section_de: 'Angaben zum Lebensmittelpunkt'
  options_de: ['Ja', 'Nein']
not_mapped: []
---

## Purpose
The consumer is the Zurich source-tax calculator on the canton's website, "the one that gives you the tariff
code" (S3:T-12). HR operates it: HR clicks through it with the employee's answers (S3:T-12) and applies the
tariff it returns. Zurich is used for every employee, whatever canton (S3:T-12, S3:T-13, X-04).

This output applies only to employees who are liable to source tax (`applies_when: source_tax_liable`, D-03).
Nobody else answers calculator questions. We do **not** compute the tariff ourselves (D-16): the calculator stays
the authority, and HR records the result line it shows.

Hand-over (D-20): on every confirmation the product hands the platform this payload, in the order of the
mappings below (= calculator order). Each entry carries everything HR needs to click through the calculator
without any other file: the calculator question name (`target`), the German question text (`question_de`, for
`withChildren` the variant in `question_de_variants`), the German section (`section_de`), and the German option
label to click (`value`), which is always one of the labels in `options_de`. `question_de`, `section_de` and
`options_de` are copied verbatim from the calculator catalogue (`sources/S1-zh-calculator/questions.md`, generated
from the crawl); builders do not need that file.

## Mapping notes
Every one of the 22 calculator questions is mapped; `not_mapped` is empty.

| Calculator question | German question text (`question_de`) | German option label produced | From | Mapped when |
|---|---|---|---|---|
| `incomeType` | Für welche Einkünfte möchten Sie den Quellensteuertarif ermitteln? | "Erwerbseinkommen" (constant) | `tax_income_type` (D-12) | always |
| `civilStatus` | Zivilstand | "Verheiratet oder eingetragene Partnerschaft" / "Ledig, Geschieden, Getrennt, Verwitwet" | `tax_civil_status` | always |
| `religiousAffiliation` | Konfession | "röm.-kath., christ.-kath., evang.-ref." / "Keine oder andere" | `church_member` | always |
| `partnerEmployed` | Ist der Ehegatte / eingetragene Partner erwerbstätig oder bezieht er/sie Ersatzeinkünfte? | "Ja" / "Nein" | `spouse_has_income` | married or registered partnership |
| `withChildren` | married group: Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner? · other group: Leibliche oder adoptierte Kinder der Person? | "Ja" / "Nein" | `has_children` (= at least one entry in `children`) | always |
| `child-N__childGroup` | Kind minderjährig oder volljährig und in Erstausbildung? | "Minderjährig" / "Volljährig und in Erstausbildung" | `child_group` | every child |
| `child-N__childInSameHousehold` | Wohnsitz des Kindes im selben Haushalt? | "Ja" / "Nein" | `child_in_same_household` | every child |
| `child-N__parentalCareCustody` | Elterliche Sorge (options Geteiltes / Alleiniges Sorgerecht) | "Geteiltes Sorgerecht" / "Alleiniges Sorgerecht" | `child_custody_type` | when asked |
| `child-N__parentalCare` | Elterliche Sorge (options Ja / Nein) | "Ja" / "Nein" | `child_has_custody` | when asked |
| `child-N__custody` | Geteiltes Sorgerecht | "Ja" / "Nein" | `child_shared_custody` | when asked |
| `child-N__household` | Gemeinsamer Haushalt mit dem anderen Elternteil? | "Ja" / "Nein" | `child_common_household_other_parent` | when asked |
| `child-N__alternatingCustody` | Alternierende Obhut? | "Ja" / "Nein" | `child_alternating_care` | when asked |
| `child-N__mainFinancialContributor` | Wer leistet den grösseren finanziellen Beitrag an den Unterhalt des Kindes? | "Quellensteuerpflichtige Person" / "Anderer Elternteil" | `child_main_financial_contributor` | when asked |
| `child-N__financiallySupported` | Wird zur Hauptsache (mehr als 50%) für den Kindsunterhalt aufgekommen? | "Ja" / "Nein" | `child_mainly_supported` | when asked |
| `centerOfLife__residenceInSwitzerland` | Hauptwohnsitz in der Schweiz? | "Ja" / "Nein" | `lives_in_switzerland` | always |
| `centerOfLife__country` | Wohnsitzstaat | "Deutschland" / "Liechtenstein" / "Anderes Land" | `residence_country_group` | lives abroad |
| `centerOfLife__dailyReturnToGermany` | Tägliche Rückkehr an den Hauptwohnsitz in Deutschland? | "Ja" / "Nein" | `daily_return_germany` | lives in Germany |
| `centerOfLife__gre1_gre2` | Ansässigkeitsbescheinigung beigebracht? | "Ja" / "Nein" | `residence_certificate_provided` | Germany, daily return |
| `centerOfLife__dailyReturnToCountryOfResidenceReasonable` | Tägliche Rückkehr grundsätzlich zumutbar (weniger als 100km Fahrdistanz)? | "Ja" / "Nein" | `daily_return_reasonable` | Germany, no daily return |
| `centerOfLife__gre3` | Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht? | "Ja" / "Nein" | `proof_non_return_days_over_60` | Germany, no daily return, return reasonable |
| `centerOfLife__dailyReturnToLiechtenstein` | Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein? | "Ja" / "Nein" | `daily_return_liechtenstein` | lives in Liechtenstein |
| `centerOfLife__moreThanFortyFiveNonReturnDays` | Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr? | "Ja" / "Nein" | `non_return_days_over_45` | Liechtenstein, no daily return |

- Booleans: `true` → "Ja", `false` → "Nein".
- **Question texts are verbatim and complete.** "Zivilstand", "Konfession", "Wohnsitzstaat", "Elterliche Sorge",
  "Geteiltes Sorgerecht" and "Alternierende Obhut?" are the calculator's full question texts, not short names.
- **Two questions read "Elterliche Sorge".** `child-N__parentalCareCustody` (options "Geteiltes Sorgerecht" /
  "Alleiniges Sorgerecht"; minor child in the household) and `child-N__parentalCare` (options "Ja" / "Nein";
  minor child outside the household, civil-status group "Ledig, Geschieden, Getrennt, Verwitwet"). They never
  appear in the same child block. Tell them apart by the calculator name and the options.
- **"Geteiltes Sorgerecht" is two different things:** the question text of `child-N__custody` (options "Ja" /
  "Nein"; minor child outside the household, group "Verheiratet oder eingetragene Partnerschaft") AND an option
  label of `child-N__parentalCareCustody`. Each entry of the payload says which one it is (`target`).
- **Wording variants.** The cross-border questions have a second wording with "während oder vor Bezug der
  Ersatzeinkünfte"; the crawl shows it only on the Ersatzeinkünfte branch (e.g. S1:node:11), which is never
  reached (D-12, X-03). `question_de` gives the Erwerbseinkommen wording (e.g. S1:node:62). `withChildren` has
  one wording per civil-status group (S1:node:8, S1:node:9; OQ-09). Option labels are the same in all variants.
- **Children:** the `child-N__` mappings are evaluated once per entry of `children`, in list order: entry 1 →
  `child-1__...`, entry 2 → `child-2__...` (the calculator adds blocks with "Ein weiteres Kind erfassen",
  S1:withChildren). Only the per-child questions that are asked for that child are in the payload. The option
  "weder noch" of `childGroup` is never produced: such children are not collected because they give the same
  result as no child (D-14; verified on 60 of 60 crawled end states by `pipeline/checks/verify_d14.py`). The effect
  of two or more children was not observed in the crawl (OQ-07).
- **Result:** the first line of the calculator result is either "Tarif: <code>" (e.g. "Tarif: A0N") or
  "Grundsätzlich keine Quellensteuerpflicht". **Every** result for a Liechtenstein resident, tariff or not, carries
  the second line "Unter Vorbehalt des Doppelbesteuerungsabkommens" (e.g. S1:leaf:125 no liability, S1:leaf:217
  "Tarif: A0N", S1:leaf:210 "Tarif: A0Y"); no other result does. "Grundsätzlich keine Quellensteuerpflicht" is
  final for now (D-02, OQ-11); HR sees the note `HR:liechtenstein_result_note`.
- Answers given as "not yet" for documents (D-19) map to "Nein"; HR re-runs the calculator when the document
  arrives (`HR:task_cross_border_followup`).
- A confirmed change of any value in this payload creates the HR task "Update <Zurich source tax>" (D-21; see
  `process.md`): HR re-runs the calculator.
