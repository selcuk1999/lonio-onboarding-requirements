# S1 — Zürich source-tax calculator: outcomes

Generated. Every distinct result, how many end states lead to it, and one example path.

## Grundsätzlich keine Quellensteuerpflicht / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 202 (e.g. `S1:leaf:33`)
- Example path: incomeType=“Ersatzeinkünfte” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Ja”

## Tarif: A0N

- End states: 50 (e.g. `S1:leaf:35`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: A0N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 10 (e.g. `S1:leaf:217`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: A0Y

- End states: 50 (e.g. `S1:leaf:31`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: A0Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 10 (e.g. `S1:leaf:210`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: A1N

- End states: 5 (e.g. `S1:leaf:250`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Ja” → child-N__childGroup=“Volljährig und in Erstausbildung” → child-N__childInSameHousehold=“Nein” → child-N__financiallySupported=“Ja” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: A1N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 1 (e.g. `S1:leaf:931`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Ja” → child-N__childGroup=“Volljährig und in Erstausbildung” → child-N__childInSameHousehold=“Nein” → child-N__financiallySupported=“Ja” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: A1Y

- End states: 5 (e.g. `S1:leaf:190`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Ja” → child-N__childGroup=“Volljährig und in Erstausbildung” → child-N__childInSameHousehold=“Nein” → child-N__financiallySupported=“Ja” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: A1Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 1 (e.g. `S1:leaf:797`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Ja” → child-N__childGroup=“Volljährig und in Erstausbildung” → child-N__childInSameHousehold=“Nein” → child-N__financiallySupported=“Ja” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: B0N

- End states: 45 (e.g. `S1:leaf:88`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Nein” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: B0N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 9 (e.g. `S1:leaf:460`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Nein” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: B0Y

- End states: 45 (e.g. `S1:leaf:60`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Nein” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: B0Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 9 (e.g. `S1:leaf:342`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Nein” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: B1N

- End states: 35 (e.g. `S1:leaf:456`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Nein” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: B1N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 7 (e.g. `S1:leaf:1332`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Nein” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: B1Y

- End states: 35 (e.g. `S1:leaf:292`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Nein” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: B1Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 7 (e.g. `S1:leaf:1048`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Nein” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: C0N

- End states: 45 (e.g. `S1:leaf:84`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Ja” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: C0N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 9 (e.g. `S1:leaf:443`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Ja” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: C0Y

- End states: 45 (e.g. `S1:leaf:47`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Ja” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: C0Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 9 (e.g. `S1:leaf:296`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Ja” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: C1N

- End states: 35 (e.g. `S1:leaf:418`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Ja” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: C1N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 7 (e.g. `S1:leaf:1281`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Ja” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: C1Y

- End states: 35 (e.g. `S1:leaf:219`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Ja” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: C1Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 7 (e.g. `S1:leaf:829`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Ja” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: G

- End states: 5 (e.g. `S1:leaf:5`)
- Example path: incomeType=“Ersatzeinkünfte” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: G / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 1 (e.g. `S1:leaf:67`)
- Example path: incomeType=“Ersatzeinkünfte” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: H1N

- End states: 35 (e.g. `S1:leaf:244`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: H1N / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 7 (e.g. `S1:leaf:912`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: H1Y

- End states: 35 (e.g. `S1:leaf:189`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Ja”

## Tarif: H1Y / Unter Vorbehalt des Doppelbesteuerungsabkommens

- End states: 7 (e.g. `S1:leaf:792`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Liechtenstein” → centerOfLife__dailyReturnToLiechtenstein=“Nein” → centerOfLife__moreThanFortyFiveNonReturnDays=“Ja”

## Tarif: L0N

- End states: 20 (e.g. `S1:leaf:212`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: L0Y

- End states: 20 (e.g. `S1:leaf:207`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: L1N

- End states: 2 (e.g. `S1:leaf:936`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Ja” → child-N__childGroup=“Volljährig und in Erstausbildung” → child-N__childInSameHousehold=“Nein” → child-N__financiallySupported=“Ja” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: L1Y

- End states: 2 (e.g. `S1:leaf:793`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Ja” → child-N__childGroup=“Volljährig und in Erstausbildung” → child-N__childInSameHousehold=“Nein” → child-N__financiallySupported=“Ja” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: M0N

- End states: 18 (e.g. `S1:leaf:451`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Nein” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: M0Y

- End states: 18 (e.g. `S1:leaf:346`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Nein” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: M1N

- End states: 14 (e.g. `S1:leaf:1327`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Nein” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: M1Y

- End states: 14 (e.g. `S1:leaf:1052`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Nein” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: N0N

- End states: 18 (e.g. `S1:leaf:439`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Ja” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: N0Y

- End states: 18 (e.g. `S1:leaf:304`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Ja” → withChildren=“Nein” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: N1N

- End states: 14 (e.g. `S1:leaf:1268`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“Keine oder andere” → partnerEmployed=“Ja” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: N1Y

- End states: 14 (e.g. `S1:leaf:825`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Verheiratet oder eingetragene Partnerschaft” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → partnerEmployed=“Ja” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: P1N

- End states: 14 (e.g. `S1:leaf:908`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“Keine oder andere” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: P1Y

- End states: 14 (e.g. `S1:leaf:788`)
- Example path: incomeType=“Erwerbseinkommen” → civilStatus=“Ledig, Geschieden, Getrennt, Verwitwet” → religiousAffiliation=“röm.-kath., christ.-kath., evang.-ref.” → withChildren=“Ja” → child-N__childGroup=“Minderjährig” → child-N__childInSameHousehold=“Ja” → child-N__parentalCareCustody=“Alleiniges Sorgerecht” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”

## Tarif: Q

- End states: 2 (e.g. `S1:leaf:52`)
- Example path: incomeType=“Ersatzeinkünfte” → centerOfLife__residenceInSwitzerland=“Nein” → centerOfLife__country=“Deutschland” → centerOfLife__dailyReturnToGermany=“Ja” → centerOfLife__gre1_gre2=“Ja”
