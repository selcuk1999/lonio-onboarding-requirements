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
- target: S1:civilStatus
  value: tax_civil_status
  sources: ['S1:civilStatus', D-08]
  required: true
- target: S1:religiousAffiliation
  value: '''röm.-kath., christ.-kath., evang.-ref.'' if church_member else ''Keine oder andere'''
  sources: ['S1:religiousAffiliation', D-13]
  required: true
- target: S1:partnerEmployed
  value: '''Ja'' if spouse_has_income else ''Nein'''
  when: civil_status in ('married', 'registered_partnership')
  sources: ['S1:partnerEmployed']
  required: true
- target: S1:withChildren
  value: '''Ja'' if has_children else ''Nein'''
  sources: ['S1:withChildren', D-14]
  required: true
- target: S1:child-N__childGroup
  for_each: children
  value: '{''minor'': ''Minderjährig'', ''adult_in_first_education'': ''Volljährig und in Erstausbildung''}[child_group]'
  sources: ['S1:child-N__childGroup', D-14]
  required: true
- target: S1:child-N__childInSameHousehold
  for_each: children
  value: '''Ja'' if child_in_same_household else ''Nein'''
  sources: ['S1:child-N__childInSameHousehold']
  required: true
- target: S1:child-N__parentalCareCustody
  for_each: children
  value: '{''shared'': ''Geteiltes Sorgerecht'', ''sole'': ''Alleiniges Sorgerecht''}[child_custody_type]'
  when: child_custody_type != None
  sources: ['S1:child-N__parentalCareCustody']
  required: true
- target: S1:child-N__parentalCare
  for_each: children
  value: '''Ja'' if child_has_custody else ''Nein'''
  when: child_has_custody != None
  sources: ['S1:child-N__parentalCare']
  required: true
- target: S1:child-N__custody
  for_each: children
  value: '''Ja'' if child_shared_custody else ''Nein'''
  when: child_shared_custody != None
  sources: ['S1:child-N__custody']
  required: true
- target: S1:child-N__household
  for_each: children
  value: '''Ja'' if child_common_household_other_parent else ''Nein'''
  when: child_common_household_other_parent != None
  sources: ['S1:child-N__household']
  required: true
- target: S1:child-N__alternatingCustody
  for_each: children
  value: '''Ja'' if child_alternating_care else ''Nein'''
  when: child_alternating_care != None
  sources: ['S1:child-N__alternatingCustody']
  required: true
- target: S1:child-N__mainFinancialContributor
  for_each: children
  value: '{''me'': ''Quellensteuerpflichtige Person'', ''other_parent'': ''Anderer Elternteil''}[child_main_financial_contributor]'
  when: child_main_financial_contributor != None
  sources: ['S1:child-N__mainFinancialContributor']
  required: true
- target: S1:child-N__financiallySupported
  for_each: children
  value: '''Ja'' if child_mainly_supported else ''Nein'''
  when: child_mainly_supported != None
  sources: ['S1:child-N__financiallySupported']
  required: true
- target: S1:centerOfLife__residenceInSwitzerland
  value: '''Ja'' if lives_in_switzerland else ''Nein'''
  sources: ['S1:centerOfLife__residenceInSwitzerland', D-07]
  required: true
- target: S1:centerOfLife__country
  value: '{''DE'': ''Deutschland'', ''LI'': ''Liechtenstein'', ''other'': ''Anderes Land''}[residence_country_group]'
  when: not lives_in_switzerland
  sources: ['S1:centerOfLife__country', D-07]
  required: true
- target: S1:centerOfLife__dailyReturnToGermany
  value: '''Ja'' if daily_return_germany else ''Nein'''
  when: residence_country_group == 'DE'
  sources: ['S1:centerOfLife__dailyReturnToGermany']
  required: true
- target: S1:centerOfLife__gre1_gre2
  value: '''Ja'' if residence_certificate_provided else ''Nein'''
  when: daily_return_germany == True
  sources: ['S1:centerOfLife__gre1_gre2', D-19]
  required: true
- target: S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable
  value: '''Ja'' if daily_return_reasonable else ''Nein'''
  when: daily_return_germany == False
  sources: ['S1:centerOfLife__dailyReturnToCountryOfResidenceReasonable']
  required: true
- target: S1:centerOfLife__gre3
  value: '''Ja'' if proof_non_return_days_over_60 else ''Nein'''
  when: daily_return_reasonable == True
  sources: ['S1:centerOfLife__gre3', D-19]
  required: true
- target: S1:centerOfLife__dailyReturnToLiechtenstein
  value: '''Ja'' if daily_return_liechtenstein else ''Nein'''
  when: residence_country_group == 'LI'
  sources: ['S1:centerOfLife__dailyReturnToLiechtenstein', D-02]
  required: true
- target: S1:centerOfLife__moreThanFortyFiveNonReturnDays
  value: '''Ja'' if non_return_days_over_45 else ''Nein'''
  when: daily_return_liechtenstein == False
  sources: ['S1:centerOfLife__moreThanFortyFiveNonReturnDays', D-19]
  required: true
not_mapped: []
---

## Purpose
The consumer is the Zurich source-tax calculator on the canton's website, "the one that gives you the tariff
code" (S3:T-12). HR operates it: HR clicks through it with the employee's answers (S3:T-12) and applies the
tariff it returns. Zurich is used for every employee, whatever canton (S3:T-12, S3:T-13, X-04).

This output applies only to employees who are liable to source tax (`applies_when: source_tax_liable`, D-03).
Nobody else answers calculator questions. We do **not** compute the tariff ourselves (D-16): the calculator stays
the authority, and HR records the result line it shows.

Hand-over (interim): the HR summary shows, for liable employees, the list below in calculator order: question
name, German question text and the exact German option label to click. Every value is an exact option label from
`sources/S1-zh-calculator/questions.md`.

## Mapping notes
Every one of the 22 calculator questions is mapped; `not_mapped` is empty.

| Calculator question | German option label produced | From | Mapped when |
|---|---|---|---|
| `incomeType` | "Erwerbseinkommen" (constant) | `tax_income_type` (D-12) | always |
| `civilStatus` | "Verheiratet oder eingetragene Partnerschaft" / "Ledig, Geschieden, Getrennt, Verwitwet" | `tax_civil_status` | always |
| `religiousAffiliation` | "röm.-kath., christ.-kath., evang.-ref." / "Keine oder andere" | `church_member` | always |
| `partnerEmployed` | "Ja" / "Nein" | `spouse_has_income` | married or registered partnership |
| `withChildren` | "Ja" / "Nein" | `has_children` (= at least one entry in `children`) | always |
| `child-N__childGroup` | "Minderjährig" / "Volljährig und in Erstausbildung" | `child_group` | every child |
| `child-N__childInSameHousehold` | "Ja" / "Nein" | `child_in_same_household` | every child |
| `child-N__parentalCareCustody` | "Geteiltes Sorgerecht" / "Alleiniges Sorgerecht" | `child_custody_type` | when asked |
| `child-N__parentalCare` | "Ja" / "Nein" | `child_has_custody` | when asked |
| `child-N__custody` | "Ja" / "Nein" | `child_shared_custody` | when asked |
| `child-N__household` | "Ja" / "Nein" | `child_common_household_other_parent` | when asked |
| `child-N__alternatingCustody` | "Ja" / "Nein" | `child_alternating_care` | when asked |
| `child-N__mainFinancialContributor` | "Quellensteuerpflichtige Person" / "Anderer Elternteil" | `child_main_financial_contributor` | when asked |
| `child-N__financiallySupported` | "Ja" / "Nein" | `child_mainly_supported` | when asked |
| `centerOfLife__residenceInSwitzerland` | "Ja" / "Nein" | `lives_in_switzerland` | always |
| `centerOfLife__country` | "Deutschland" / "Liechtenstein" / "Anderes Land" | `residence_country_group` | lives abroad |
| `centerOfLife__dailyReturnToGermany` | "Ja" / "Nein" | `daily_return_germany` | lives in Germany |
| `centerOfLife__gre1_gre2` | "Ja" / "Nein" | `residence_certificate_provided` | Germany, daily return |
| `centerOfLife__dailyReturnToCountryOfResidenceReasonable` | "Ja" / "Nein" | `daily_return_reasonable` | Germany, no daily return |
| `centerOfLife__gre3` | "Ja" / "Nein" | `proof_non_return_days_over_60` | Germany, no daily return, return reasonable |
| `centerOfLife__dailyReturnToLiechtenstein` | "Ja" / "Nein" | `daily_return_liechtenstein` | lives in Liechtenstein |
| `centerOfLife__moreThanFortyFiveNonReturnDays` | "Ja" / "Nein" | `non_return_days_over_45` | Liechtenstein, no daily return |

- Booleans: `true` → "Ja", `false` → "Nein".
- **Children:** the `child-N__` mappings are evaluated once per entry of `children`, in list order: entry 1 →
  `child-1__...`, entry 2 → `child-2__...` (the calculator adds blocks with "Ein weiteres Kind erfassen",
  S1:withChildren). The option "weder noch" of `childGroup` is never produced: such children are not collected
  because they give the same result as no child (D-14). The effect of two or more children was not observed in
  the crawl (OQ-07).
- **Question wording:** the calculator shows the long or short wording of `withChildren` and the employment
  (not "Ersatzeinkünfte") wording of the cross-border questions; the option labels are the same (OQ-09, X-03).
- **Result:** the first line of the calculator result is either "Tarif: <code>" (e.g. "Tarif: A0N") or
  "Grundsätzlich keine Quellensteuerpflicht". Liechtenstein results carry the second line "Unter Vorbehalt des
  Doppelbesteuerungsabkommens" (S1:leaf:125, S1:leaf:217). "Grundsätzlich keine Quellensteuerpflicht" is final for
  now (D-02, OQ-11); HR sees the note `HR:liechtenstein_result_note`.
- Answers given as "not yet" for documents (D-19) map to "Nein"; HR re-runs the calculator when the document
  arrives (`HR:task_cross_border_followup`).
