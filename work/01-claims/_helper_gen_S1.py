import yaml, json, sys
ROOT = "/home/user/lonio-onboarding-requirements"
W = "zh_source_tax"
claims = []
def add(kind, statement, evidence, quote, concept, confidence="high", note=""):
    cid = f"S1-{len(claims)+1:03d}"
    claims.append(dict(id=cid, kind=kind, statement=statement, evidence=evidence, quote=quote,
                       who=W, concept=concept, supersedes=[], confidence=confidence, note=note))
    return cid
def q(n): return f"S1:{n}"
def lv(*ns): return [f"S1:leaf:{n}" for n in ns]
def nd(*ns): return [f"S1:node:{n}" for n in ns]
CB = nd(14, 19, 20, 24, 42, 46)   # child-block nodes in tree.md
CRAWL_NOTE = "Derived from the crawled end states (catalog.json answers per leaf); the tree.md prints only one of the 6 child-block variants."

# ---------------- incomeType ----------------
c = "tax.income_type"
add("data_need", "The Zurich source-tax calculator first asks for which kind of income the tariff is determined (employment income or replacement income).",
    [q("incomeType")], "Für welche Einkünfte möchten Sie den Quellensteuertarif ermitteln?", c)
add("option_list", "Income type options (complete): \"Erwerbseinkommen\", \"Ersatzeinkünfte\".",
    [q("incomeType")], "“Erwerbseinkommen” · “Ersatzeinkünfte”", c)
add("condition", "The income type question is always asked; it is the first question and splits the tree into an Erwerbseinkommen branch and an Ersatzeinkünfte branch.",
    [q("incomeType"), "S1:node:0"], "- **incomeType** = “Erwerbseinkommen” ... - **incomeType** = “Ersatzeinkünfte”", c)
add("condition", "In the Ersatzeinkünfte branch the calculator asks no personal questions (civil status, confession, partner, children); it goes directly to the residence questions.",
    [q("incomeType"), q("centerOfLife__residenceInSwitzerland")],
    "- **incomeType** = “Ersatzeinkünfte” - **centerOfLife__residenceInSwitzerland** = “Ja” → **Tarif: G**", c)

# ---------------- civilStatus ----------------
c = "person.civil_status"
add("data_need", "The calculator needs the civil status of the person liable to source tax.",
    [q("civilStatus")], "Zivilstand", c)
add("option_list", "Civil status options (complete, two grouped values): \"Verheiratet oder eingetragene Partnerschaft\", \"Ledig, Geschieden, Getrennt, Verwitwet\".",
    [q("civilStatus")], "“Verheiratet oder eingetragene Partnerschaft” · “Ledig, Geschieden, Getrennt, Verwitwet”", c,
    note="Single, divorced, separated and widowed are one option; married and registered partnership are one option.")
add("condition", "Civil status is asked only when the income type is Erwerbseinkommen.",
    [q("civilStatus"), q("incomeType")], "`incomeType` = “Erwerbseinkommen”", c)

# ---------------- residenceInSwitzerland ----------------
c = "person.main_residence_in_switzerland"
add("data_need", "The calculator needs to know whether the person's main residence (Hauptwohnsitz) is in Switzerland.",
    [q("centerOfLife__residenceInSwitzerland")], "Hauptwohnsitz in der Schweiz?", c)
add("option_list", "Main residence in Switzerland options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__residenceInSwitzerland")], "Hauptwohnsitz in der Schweiz? Ja Nein", c)
add("condition", "Main residence in Switzerland is asked in both branches (Erwerbseinkommen and Ersatzeinkünfte), after all preceding questions are answered; in the Erwerbseinkommen branch it comes after the children questions.",
    [q("centerOfLife__residenceInSwitzerland"), q("incomeType")],
    "**withChildren** = “Nein” - **centerOfLife__residenceInSwitzerland** = “Ja” ... **incomeType** = “Ersatzeinkünfte” - **centerOfLife__residenceInSwitzerland** = “Ja”", c)

# ---------------- religiousAffiliation ----------------
c = "person.religious_affiliation"
add("data_need", "The calculator needs the person's confession (Konfession).",
    [q("religiousAffiliation")], "Konfession", c)
add("option_list", "Confession options (complete, two grouped values): \"röm.-kath., christ.-kath., evang.-ref.\", \"Keine oder andere\".",
    [q("religiousAffiliation")], "“röm.-kath., christ.-kath., evang.-ref.” · “Keine oder andere”", c)
add("condition", "Confession is asked only when the income type is Erwerbseinkommen.",
    [q("religiousAffiliation"), q("incomeType")], "`incomeType` = “Erwerbseinkommen”", c)

# ---------------- partnerEmployed ----------------
c = "spouse.has_income"
add("data_need", "The calculator needs to know whether the spouse / registered partner is gainfully employed or receives replacement income (Ersatzeinkünfte).",
    [q("partnerEmployed")], "Ist der Ehegatte / eingetragene Partner erwerbstätig oder bezieht er/sie Ersatzeinkünfte?", c)
add("option_list", "Partner employed options (complete): \"Ja\", \"Nein\".",
    [q("partnerEmployed")], "Ist der Ehegatte / eingetragene Partner erwerbstätig oder bezieht er/sie Ersatzeinkünfte? Ja Nein", c)
add("condition", "Partner employed is asked only when income type is Erwerbseinkommen and civil status is \"Verheiratet oder eingetragene Partnerschaft\".",
    [q("partnerEmployed"), q("civilStatus"), q("incomeType")],
    "`incomeType` = “Erwerbseinkommen” AND `civilStatus` = “Verheiratet oder eingetragene Partnerschaft”", c)

# ---------------- country ----------------
c = "person.residence_country"
add("data_need", "The calculator needs the state of residence (Wohnsitzstaat) of a person without main residence in Switzerland.",
    [q("centerOfLife__country")], "Wohnsitzstaat", c)
add("option_list", "State of residence options (complete): \"Deutschland\", \"Liechtenstein\", \"Anderes Land\". No other country is distinguished.",
    [q("centerOfLife__country")], "“Deutschland” · “Liechtenstein” · “Anderes Land”", c)
add("condition", "State of residence is asked only when main residence in Switzerland = \"Nein\" (both income types).",
    [q("centerOfLife__country"), q("centerOfLife__residenceInSwitzerland")], "`centerOfLife__residenceInSwitzerland` = “Nein”", c)

# ---------------- withChildren ----------------
c = "person.has_children"
add("data_need", "The calculator asks whether the person (or the spouses / partners) has biological or adopted children.",
    [q("withChildren")], "Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?", c)
add("option_list", "Children options (complete): \"Ja\", \"Nein\".",
    [q("withChildren")], "Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner? Ja Nein", c)
add("condition", "The children question is asked only when the income type is Erwerbseinkommen (after civil status, confession and, if married, partner employment).",
    [q("withChildren"), q("incomeType")], "`incomeType` = “Erwerbseinkommen”", c)
add("condition", "The children question has two wordings: one that includes the children of the spouses / partners, and one that only mentions the person's own children.",
    [q("withChildren")], "“Leibliche oder adoptierte Kinder der Person oder der Ehegatten bzw. Partner?” · “Leibliche oder adoptierte Kinder der Person?”", c,
    confidence="medium",
    note="questions.md lists both variants but does not say when each is shown. Presumably the shorter one appears for unmarried persons; this is not stated by the source.")

# ---------------- per-child block ----------------
add("condition", "When withChildren = \"Ja\", a per-child block of questions is asked; the block is repeated once per child, and further children are added with \"Ein weiteres Kind erfassen\" (child-1, child-2, ...).",
    [q("withChildren"), q("child-N__childGroup")] + CB, "Ein weiteres Kind erfassen", "child.block")
add("unknown", "The crawl only reached end states with a single child (child-1). How several children change the tariff (e.g. the digit in the tariff code) is not observed in the source.",
    [q("withChildren"), q("child-N__childGroup")], "Ein weiteres Kind erfassen", "child.block", confidence="medium",
    note="All 1010 crawled end states contain at most child-1 answers. Fact about crawl coverage, not a statement in the calculator.")
add("condition", "The per-child block is not identical in all 6 places it occurs: it differs by civil status (single vs. married). Married and single persons get partly different child questions (see the child-N__parentalCare, child-N__custody and child-N__mainFinancialContributor claims).",
    [q("child-N__childGroup")] + CB, "Kind minderjährig oder volljährig und in Erstausbildung?", "child.block", confidence="medium",
    note="tree.md: 'Identical question structure in every occurrence: NO - 6 variants'. " + CRAWL_NOTE)

# childGroup
c = "child.age_group"
add("data_need", "For each child, the calculator asks whether the child is a minor or of age and in first education.",
    [q("child-N__childGroup")], "Kind minderjährig oder volljährig und in Erstausbildung?", c)
add("option_list", "Child group options (complete): \"Minderjährig\", \"Volljährig und in Erstausbildung\", \"weder noch\".",
    [q("child-N__childGroup")], "“Minderjährig” · “Volljährig und in Erstausbildung” · “weder noch”", c)
add("condition", "The child group question is the first question of every per-child block (asked for each child when withChildren = \"Ja\"). Answer \"weder noch\" ends the child block without further child questions.",
    [q("child-N__childGroup"), q("withChildren")] + CB, "**child-N__childGroup** = “weder noch” → end of child block", c)

# childInSameHousehold
c = "child.lives_in_same_household"
add("data_need", "For each child, the calculator asks whether the child's residence is in the same household.",
    [q("child-N__childInSameHousehold")], "Wohnsitz des Kindes im selben Haushalt?", c)
add("option_list", "Child in same household options (complete): \"Ja\", \"Nein\".",
    [q("child-N__childInSameHousehold")], "Wohnsitz des Kindes im selben Haushalt? Ja Nein", c)
add("condition", "Child in same household is asked when child group = \"Minderjährig\".",
    [q("child-N__childInSameHousehold"), q("child-N__childGroup")], "`child-N__childGroup` = “Minderjährig”", c)
add("condition", "Child in same household is asked when child group = \"Volljährig und in Erstausbildung\".",
    [q("child-N__childInSameHousehold"), q("child-N__childGroup")], "`child-N__childGroup` = “Volljährig und in Erstausbildung”", c)

# parentalCareCustody
c = "child.parental_custody_type"
add("data_need", "For a minor child living in the same household, the calculator asks about parental custody (Elterliche Sorge): shared or sole.",
    [q("child-N__parentalCareCustody")], "Elterliche Sorge", c,
    note="Same question text \"Elterliche Sorge\" as child-N__parentalCare, but different options.")
add("option_list", "Parental custody (same household) options (complete): \"Geteiltes Sorgerecht\", \"Alleiniges Sorgerecht\".",
    [q("child-N__parentalCareCustody")], "“Geteiltes Sorgerecht” · “Alleiniges Sorgerecht”", c)
add("condition", "Parental custody type is asked when child group = \"Minderjährig\" and child in same household = \"Ja\" (single and married).",
    [q("child-N__parentalCareCustody"), q("child-N__childGroup"), q("child-N__childInSameHousehold")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Ja”", c)

# parentalCare
c = "child.has_parental_custody"
add("data_need", "For a minor child not living in the same household, the calculator asks (yes/no) whether the person has parental custody (Elterliche Sorge).",
    [q("child-N__parentalCare")], "Elterliche Sorge", c,
    note="Same question text \"Elterliche Sorge\" as child-N__parentalCareCustody, but yes/no options.")
add("option_list", "Parental custody (not same household) options (complete): \"Ja\", \"Nein\".",
    [q("child-N__parentalCare")], "Elterliche Sorge Ja Nein", c)
add("condition", "Parental custody (yes/no) is asked when child group = \"Minderjährig\" and child in same household = \"Nein\".",
    [q("child-N__parentalCare"), q("child-N__childGroup"), q("child-N__childInSameHousehold")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Nein”", c)
add("condition", "Parental custody (yes/no) appears only for persons with civil status \"Ledig, Geschieden, Getrennt, Verwitwet\"; married persons get the question \"Geteiltes Sorgerecht\" (child-N__custody) instead.",
    [q("child-N__parentalCare"), q("child-N__custody"), q("civilStatus")], "Elterliche Sorge", c, confidence="medium", note=CRAWL_NOTE)

# financiallySupported
c = "child.main_maintenance_paid"
add("data_need", "For a child of age in first education, the calculator asks whether the person mainly (more than 50%) pays for the child's maintenance.",
    [q("child-N__financiallySupported")], "Wird zur Hauptsache (mehr als 50%) für den Kindsunterhalt aufgekommen?", c)
add("option_list", "Maintenance options (complete): \"Ja\", \"Nein\".",
    [q("child-N__financiallySupported")], "Wird zur Hauptsache (mehr als 50%) für den Kindsunterhalt aufgekommen? Ja Nein", c)
add("condition", "Maintenance is asked when child group = \"Volljährig und in Erstausbildung\" and child in same household = \"Nein\".",
    [q("child-N__financiallySupported"), q("child-N__childGroup"), q("child-N__childInSameHousehold")],
    "`child-N__childGroup` = “Volljährig und in Erstausbildung” AND `child-N__childInSameHousehold` = “Nein”", c)
add("condition", "Maintenance is asked when child group = \"Volljährig und in Erstausbildung\", child in same household = \"Ja\" and common household with the other parent = \"Nein\".",
    [q("child-N__financiallySupported"), q("child-N__childGroup"), q("child-N__childInSameHousehold"), q("child-N__household")],
    "`child-N__childGroup` = “Volljährig und in Erstausbildung” AND `child-N__childInSameHousehold` = “Ja” AND `child-N__household` = “Nein”", c)

# household
c = "child.common_household_with_other_parent"
add("data_need", "The calculator asks whether the person lives in a common household with the child's other parent.",
    [q("child-N__household")], "Gemeinsamer Haushalt mit dem anderen Elternteil?", c)
add("option_list", "Common household with other parent options (complete): \"Ja\", \"Nein\".",
    [q("child-N__household")], "Gemeinsamer Haushalt mit dem anderen Elternteil? Ja Nein", c)
add("condition", "Common household with the other parent is asked when child group = \"Volljährig und in Erstausbildung\" and child in same household = \"Ja\".",
    [q("child-N__household"), q("child-N__childGroup"), q("child-N__childInSameHousehold")],
    "`child-N__childGroup` = “Volljährig und in Erstausbildung” AND `child-N__childInSameHousehold` = “Ja”", c)
add("condition", "Common household with the other parent is asked when child group = \"Minderjährig\", child in same household = \"Ja\" and parental custody = \"Geteiltes Sorgerecht\".",
    [q("child-N__household"), q("child-N__childGroup"), q("child-N__childInSameHousehold"), q("child-N__parentalCareCustody")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Ja” AND `child-N__parentalCareCustody` = “Geteiltes Sorgerecht”", c)

# custody
c = "child.shared_custody"
add("data_need", "For a minor child not living in the same household, the calculator asks whether there is shared custody (Geteiltes Sorgerecht).",
    [q("child-N__custody")], "Geteiltes Sorgerecht", c)
add("option_list", "Shared custody options (complete): \"Ja\", \"Nein\".",
    [q("child-N__custody")], "Geteiltes Sorgerecht Ja Nein", c)
add("condition", "Shared custody is asked when child group = \"Minderjährig\" and child in same household = \"Nein\".",
    [q("child-N__custody"), q("child-N__childGroup"), q("child-N__childInSameHousehold")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Nein”", c)
add("condition", "Shared custody (child-N__custody) appears only for civil status \"Verheiratet oder eingetragene Partnerschaft\"; single persons get child-N__parentalCare instead.",
    [q("child-N__custody"), q("child-N__parentalCare"), q("civilStatus")] + nd(19, 24, 42, 46),
    "**child-N__custody** = “Nein” → end of child block", c, confidence="medium", note=CRAWL_NOTE)

# alternatingCustody
c = "child.alternating_care"
add("data_need", "The calculator asks whether there is alternating care (Alternierende Obhut) for a minor child.",
    [q("child-N__alternatingCustody")], "Alternierende Obhut?", c)
add("option_list", "Alternating care options (complete): \"Ja\", \"Nein\".",
    [q("child-N__alternatingCustody")], "Alternierende Obhut? Ja Nein", c)
add("condition", "Alternating care is asked when child group = \"Minderjährig\", child in same household = \"Nein\" and shared custody = \"Ja\".",
    [q("child-N__alternatingCustody"), q("child-N__childGroup"), q("child-N__childInSameHousehold"), q("child-N__custody")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Nein” AND `child-N__custody` = “Ja”", c)
add("condition", "Alternating care is asked when child group = \"Minderjährig\", child in same household = \"Nein\" and parental custody (yes/no) = \"Ja\".",
    [q("child-N__alternatingCustody"), q("child-N__childGroup"), q("child-N__childInSameHousehold"), q("child-N__parentalCare")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Nein” AND `child-N__parentalCare` = “Ja”", c)
add("condition", "Alternating care is asked when child group = \"Minderjährig\", child in same household = \"Ja\", common household with other parent = \"Nein\" and parental custody = \"Geteiltes Sorgerecht\".",
    [q("child-N__alternatingCustody"), q("child-N__childGroup"), q("child-N__childInSameHousehold"), q("child-N__household"), q("child-N__parentalCareCustody")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Ja” AND `child-N__household` = “Nein” AND `child-N__parentalCareCustody` = “Geteiltes Sorgerecht”", c)

# mainFinancialContributor
c = "child.main_financial_contributor"
add("data_need", "The calculator asks who makes the larger financial contribution to the child's maintenance.",
    [q("child-N__mainFinancialContributor")], "Wer leistet den grösseren finanziellen Beitrag an den Unterhalt des Kindes?", c)
add("option_list", "Main financial contributor options (complete): \"Quellensteuerpflichtige Person\", \"Anderer Elternteil\".",
    [q("child-N__mainFinancialContributor")], "“Quellensteuerpflichtige Person” · “Anderer Elternteil”", c)
MFC = q("child-N__mainFinancialContributor")
add("condition", "Main financial contributor is asked when child group = \"Volljährig und in Erstausbildung\", child in same household = \"Ja\" and common household with other parent = \"Ja\".",
    [MFC, q("child-N__childGroup"), q("child-N__childInSameHousehold"), q("child-N__household")],
    "`child-N__childGroup` = “Volljährig und in Erstausbildung” AND `child-N__childInSameHousehold` = “Ja” AND `child-N__household` = “Ja”", c)
add("condition", "Main financial contributor is asked when alternating care = \"Ja\", child group = \"Minderjährig\", child in same household = \"Nein\" and shared custody = \"Ja\".",
    [MFC, q("child-N__alternatingCustody"), q("child-N__custody")],
    "`child-N__alternatingCustody` = “Ja” AND `child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Nein” AND `child-N__custody` = “Ja”", c)
add("condition", "Main financial contributor is asked when alternating care = \"Ja\", child group = \"Minderjährig\", child in same household = \"Nein\" and parental custody (yes/no) = \"Ja\".",
    [MFC, q("child-N__alternatingCustody"), q("child-N__parentalCare")],
    "`child-N__alternatingCustody` = “Ja” AND `child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Nein” AND `child-N__parentalCare` = “Ja”", c)
add("condition", "Main financial contributor is asked when child group = \"Minderjährig\", child in same household = \"Ja\", common household with other parent = \"Ja\" and parental custody = \"Geteiltes Sorgerecht\".",
    [MFC, q("child-N__household"), q("child-N__parentalCareCustody")],
    "`child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Ja” AND `child-N__household` = “Ja” AND `child-N__parentalCareCustody` = “Geteiltes Sorgerecht”", c)
add("condition", "Main financial contributor is asked when alternating care = \"Ja\", child group = \"Minderjährig\", child in same household = \"Ja\", common household with other parent = \"Nein\" and parental custody = \"Geteiltes Sorgerecht\".",
    [MFC, q("child-N__alternatingCustody"), q("child-N__household"), q("child-N__parentalCareCustody")],
    "`child-N__alternatingCustody` = “Ja” AND `child-N__childGroup` = “Minderjährig” AND `child-N__childInSameHousehold` = “Ja” AND `child-N__household` = “Nein” AND `child-N__parentalCareCustody` = “Geteiltes Sorgerecht”", c)
add("condition", "When the child lives in the same household and there is a common household with the other parent (minor with shared custody, or of age in first education), the main financial contributor is asked only of single persons (\"Ledig, Geschieden, Getrennt, Verwitwet\"); for married persons the child block ends there.",
    [MFC, q("child-N__household"), q("civilStatus")] + nd(19, 24, 42, 46),
    "**child-N__household** = “Ja” → end of child block", c, confidence="medium", note=CRAWL_NOTE)

# ---------------- cross-border: Germany ----------------
ERS_NOTE = "questions.md lists both wordings without stating the trigger; the Ersatzeinkünfte wording names the replacement income explicitly, so it is the one used in the Ersatzeinkünfte branch."
c = "cross_border.daily_return_germany"
add("data_need", "For residents of Germany, the calculator asks whether the person returns daily to the main residence in Germany.",
    [q("centerOfLife__dailyReturnToGermany")], "Tägliche Rückkehr an den Hauptwohnsitz in Deutschland?", c)
add("option_list", "Daily return to Germany options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__dailyReturnToGermany")], "Tägliche Rückkehr an den Hauptwohnsitz in Deutschland während oder vor Bezug der Ersatzeinkünfte? Ja Nein", c)
add("condition", "Daily return to Germany is asked when main residence in Switzerland = \"Nein\" and state of residence = \"Deutschland\".",
    [q("centerOfLife__dailyReturnToGermany"), q("centerOfLife__residenceInSwitzerland"), q("centerOfLife__country")],
    "`centerOfLife__residenceInSwitzerland` = “Nein” AND `centerOfLife__country` = “Deutschland”", c)
add("condition", "The wording of the daily-return-to-Germany question differs for Ersatzeinkünfte: it adds \"während oder vor Bezug der Ersatzeinkünfte\" (during or before receiving the replacement income).",
    [q("centerOfLife__dailyReturnToGermany"), q("incomeType")],
    "“Tägliche Rückkehr an den Hauptwohnsitz in Deutschland während oder vor Bezug der Ersatzeinkünfte?” · “Tägliche Rückkehr an den Hauptwohnsitz in Deutschland?”", c,
    confidence="medium", note=ERS_NOTE)

c = "cross_border.residence_certificate_provided"
add("data_need", "For residents of Germany who return daily, the calculator asks whether a certificate of residence (Ansässigkeitsbescheinigung) has been provided.",
    [q("centerOfLife__gre1_gre2")], "Ansässigkeitsbescheinigung beigebracht?", c)
add("option_list", "Certificate of residence options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__gre1_gre2")], "Ansässigkeitsbescheinigung beigebracht? Ja Nein", c)
add("condition", "Certificate of residence is asked when main residence in Switzerland = \"Nein\", state of residence = \"Deutschland\" and daily return to Germany = \"Ja\".",
    [q("centerOfLife__gre1_gre2"), q("centerOfLife__dailyReturnToGermany"), q("centerOfLife__country")],
    "`centerOfLife__residenceInSwitzerland` = “Nein” AND `centerOfLife__country` = “Deutschland” AND `centerOfLife__dailyReturnToGermany` = “Ja”", c,
    note="This question has a single wording; no Ersatzeinkünfte variant is listed.")

c = "cross_border.daily_return_reasonable"
add("data_need", "For residents of Germany who do not return daily, the calculator asks whether a daily return would in principle be reasonable (less than 100 km driving distance).",
    [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable")], "Tägliche Rückkehr grundsätzlich zumutbar (weniger als 100km Fahrdistanz)?", c)
add("option_list", "Daily return reasonable options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable")], "Tägliche Rückkehr grundsätzlich zumutbar während oder vor Bezug der Ersatzeinkünfte (weniger als 100km Fahrdistanz)? Ja Nein", c)
add("format", "The calculator defines a daily return as reasonable in principle when the driving distance is less than 100 km.",
    [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable")], "(weniger als 100km Fahrdistanz)", c)
add("condition", "Daily return reasonable is asked when main residence in Switzerland = \"Nein\", state of residence = \"Deutschland\" and daily return to Germany = \"Nein\".",
    [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable"), q("centerOfLife__dailyReturnToGermany"), q("centerOfLife__country")],
    "`centerOfLife__residenceInSwitzerland` = “Nein” AND `centerOfLife__country` = “Deutschland” AND `centerOfLife__dailyReturnToGermany` = “Nein”", c)
add("condition", "The wording of the daily-return-reasonable question differs for Ersatzeinkünfte: it adds \"während oder vor Bezug der Ersatzeinkünfte\".",
    [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable"), q("incomeType")],
    "“Tägliche Rückkehr grundsätzlich zumutbar (weniger als 100km Fahrdistanz)?” · “Tägliche Rückkehr grundsätzlich zumutbar während oder vor Bezug der Ersatzeinkünfte (weniger als 100km Fahrdistanz)?”", c,
    confidence="medium", note=ERS_NOTE)

c = "cross_border.proof_non_return_days_over_60"
add("data_need", "For residents of Germany for whom a daily return is reasonable but who do not return daily, the calculator asks whether proof of more than 60 work-related non-return days in the calendar year has been provided.",
    [q("centerOfLife__gre3")], "Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht?", c)
add("option_list", "Proof of more than 60 non-return days options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__gre3")], "Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht während oder vor Bezug der Ersatzeinkünfte? Ja Nein", c)
add("condition", "Proof of more than 60 non-return days is asked when main residence in Switzerland = \"Nein\", state of residence = \"Deutschland\", daily return to Germany = \"Nein\" and daily return reasonable = \"Ja\".",
    [q("centerOfLife__gre3"), q("centerOfLife__dailyReturnToCountryOfResidenceReasonable"), q("centerOfLife__dailyReturnToGermany")],
    "`centerOfLife__residenceInSwitzerland` = “Nein” AND `centerOfLife__country` = “Deutschland” AND `centerOfLife__dailyReturnToGermany` = “Nein” AND `centerOfLife__dailyReturnToCountryOfResidenceReasonable` = “Ja”", c)
add("condition", "The wording of the 60-non-return-days question differs for Ersatzeinkünfte: it adds \"während oder vor Bezug der Ersatzeinkünfte\".",
    [q("centerOfLife__gre3"), q("incomeType")],
    "“Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht während oder vor Bezug der Ersatzeinkünfte?” · “Nachweis von mehr als 60 beruflich bedingten Nichtrückkehrtagen im Kalenderjahr beigebracht?”", c,
    confidence="medium", note=ERS_NOTE)

# ---------------- cross-border: Liechtenstein ----------------
c = "cross_border.daily_return_liechtenstein"
add("data_need", "For residents of Liechtenstein, the calculator asks whether the person returns daily to the main residence in Liechtenstein.",
    [q("centerOfLife__dailyReturnToLiechtenstein")], "Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein?", c)
add("option_list", "Daily return to Liechtenstein options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__dailyReturnToLiechtenstein")], "Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein während oder vor Bezug der Ersatzeinkünfte? Ja Nein", c)
add("condition", "Daily return to Liechtenstein is asked when main residence in Switzerland = \"Nein\" and state of residence = \"Liechtenstein\".",
    [q("centerOfLife__dailyReturnToLiechtenstein"), q("centerOfLife__residenceInSwitzerland"), q("centerOfLife__country")],
    "`centerOfLife__residenceInSwitzerland` = “Nein” AND `centerOfLife__country` = “Liechtenstein”", c)
add("condition", "The wording of the daily-return-to-Liechtenstein question differs for Ersatzeinkünfte: it adds \"während oder vor Bezug der Ersatzeinkünfte\".",
    [q("centerOfLife__dailyReturnToLiechtenstein"), q("incomeType")],
    "“Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein während oder vor Bezug der Ersatzeinkünfte?” · “Tägliche Rückkehr an den Hauptwohnsitz in Liechtenstein?”", c,
    confidence="medium", note=ERS_NOTE)

c = "cross_border.non_return_days_over_45"
add("data_need", "For residents of Liechtenstein who do not return daily, the calculator asks whether there are more than 45 work-related non-return days in the calendar year.",
    [q("centerOfLife__moreThanFortyFiveNonReturnDays")], "Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr?", c)
add("option_list", "More than 45 non-return days options (complete): \"Ja\", \"Nein\".",
    [q("centerOfLife__moreThanFortyFiveNonReturnDays")], "Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr während oder vor Bezug der Ersatzeinkünfte? Ja Nein", c)
add("condition", "More than 45 non-return days is asked when main residence in Switzerland = \"Nein\", state of residence = \"Liechtenstein\" and daily return to Liechtenstein = \"Nein\".",
    [q("centerOfLife__moreThanFortyFiveNonReturnDays"), q("centerOfLife__dailyReturnToLiechtenstein"), q("centerOfLife__country")],
    "`centerOfLife__residenceInSwitzerland` = “Nein” AND `centerOfLife__country` = “Liechtenstein” AND `centerOfLife__dailyReturnToLiechtenstein` = “Nein”", c)
add("condition", "The wording of the 45-non-return-days question differs for Ersatzeinkünfte: it adds \"während oder vor Bezug der Ersatzeinkünfte\".",
    [q("centerOfLife__moreThanFortyFiveNonReturnDays"), q("incomeType")],
    "“Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr während oder vor Bezug der Ersatzeinkünfte?” · “Mehr als 45 beruflich bedingte Nichtrückkehrtage im Kalenderjahr?”", c,
    confidence="medium", note=ERS_NOTE)

# ================= RULES: liability =================
L = "tax.source_tax_liability"
LI = [q("centerOfLife__country"), q("centerOfLife__dailyReturnToLiechtenstein")]
add("rule", "Resident of Liechtenstein who returns daily to the main residence in Liechtenstein (dailyReturnToLiechtenstein = \"Ja\"): result \"Grundsätzlich keine Quellensteuerpflicht\" (in principle no source-tax liability), subject to the double taxation agreement. Holds for every civil status, confession, partner and child combination.",
    LI + lv(121, 125, 171, 198, 267, 279, 533),
    "**centerOfLife__dailyReturnToLiechtenstein** = “Ja” → **Grundsätzlich keine Quellensteuerpflicht** (Unter Vorbehalt des Doppelbesteuerungsabkommens)", L)
add("rule", "Resident of Liechtenstein who does not return daily and has not more than 45 work-related non-return days (moreThanFortyFiveNonReturnDays = \"Nein\"): result \"Grundsätzlich keine Quellensteuerpflicht\", subject to the double taxation agreement.",
    LI + [q("centerOfLife__moreThanFortyFiveNonReturnDays")] + lv(211, 216, 297, 343, 444, 458),
    "**centerOfLife__moreThanFortyFiveNonReturnDays** = “Nein” → **Grundsätzlich keine Quellensteuerpflicht** (Unter Vorbehalt des Doppelbesteuerungsabkommens)", L)
add("rule", "Resident of Liechtenstein who does not return daily and has more than 45 work-related non-return days: liable to source tax with the same tariff as a Swiss resident (A/B/C/H...), marked \"Unter Vorbehalt des Doppelbesteuerungsabkommens\".",
    LI + [q("centerOfLife__moreThanFortyFiveNonReturnDays")] + lv(210, 217, 296, 342, 443, 460),
    "**centerOfLife__moreThanFortyFiveNonReturnDays** = “Ja” → **Tarif: C0Y** (Unter Vorbehalt des Doppelbesteuerungsabkommens)", L)
add("rule", "Ersatzeinkünfte, resident of Liechtenstein: daily return = \"Ja\" gives \"Grundsätzlich keine Quellensteuerpflicht\"; daily return = \"Nein\" with not more than 45 non-return days gives \"Grundsätzlich keine Quellensteuerpflicht\"; with more than 45 non-return days gives Tarif G. All subject to the double taxation agreement.",
    [q("incomeType")] + LI + [q("centerOfLife__moreThanFortyFiveNonReturnDays")] + lv(33, 67, 68),
    "**centerOfLife__dailyReturnToLiechtenstein** = “Ja” → **Grundsätzlich keine Quellensteuerpflicht** (Unter Vorbehalt des Doppelbesteuerungsabkommens) `leaf:33`", L)
add("rule", "\"Grundsätzlich keine Quellensteuerpflicht\" is reached only by residents of Liechtenstein (202 of 1010 end states). No answer combination for Swiss residents, residents of Germany or \"Anderes Land\" leads to it.",
    [q("centerOfLife__country"), q("centerOfLife__residenceInSwitzerland")] + lv(33, 121, 211),
    "Grundsätzlich keine Quellensteuerpflicht", L, confidence="medium",
    note="Negative finding computed over all crawled end states (outcomes.md: 202 end states with this result, all with centerOfLife__country = Liechtenstein).")
add("rule", "Residents of Germany always receive a tariff (never \"Grundsätzlich keine Quellensteuerpflicht\"), either a standard tariff or a Germany-specific tariff letter (L/M/N/P/Q).",
    [q("centerOfLife__country"), q("centerOfLife__dailyReturnToGermany")] + lv(207, 205, 349, 52),
    "**centerOfLife__country** = “Deutschland”", L, confidence="medium",
    note="Negative finding computed over all crawled end states.")
add("rule", "Every result for a resident of Liechtenstein (no liability or a tariff) carries \"Unter Vorbehalt des Doppelbesteuerungsabkommens\"; no result for any other residence carries it.",
    [q("centerOfLife__country")] + lv(171, 296, 67),
    "Unter Vorbehalt des Doppelbesteuerungsabkommens", L, confidence="medium",
    note="Computed over all crawled end states.")

# ================= RULES: tariff letter =================
T = "tax.tariff_code"
add("rule", "Swiss resident (main residence in Switzerland = \"Ja\"): the result is a standard tariff (A, B, C or H with digit and Y/N for Erwerbseinkommen; G for Ersatzeinkünfte).",
    [q("centerOfLife__residenceInSwitzerland")] + lv(31, 35, 47, 60, 84, 88, 5),
    "**centerOfLife__residenceInSwitzerland** = “Ja” → **Tarif: A0Y**", T)
add("rule", "Resident of \"Anderes Land\" (not Germany, not Liechtenstein): same tariff as a Swiss resident with the same other answers; no further cross-border questions are asked.",
    [q("centerOfLife__country")] + lv(66, 71, 98, 114, 154, 159, 18),
    "**centerOfLife__country** = “Anderes Land” → **Tarif: A0Y**", T)
add("rule", "Tariff letter A: civil status \"Ledig, Geschieden, Getrennt, Verwitwet\" with no child that counts for the tariff (A0), or with an only child of age in first education outside the household who is mainly supported (A1).",
    [q("civilStatus")] + lv(31, 35, 63, 190, 250), "Tarif: A0Y", T)
add("rule", "Tariff letter H: civil status \"Ledig, Geschieden, Getrennt, Verwitwet\" with a child that counts for the tariff (always H1), except an only child of age in first education living outside the household, which gives A1.",
    [q("civilStatus"), q("withChildren")] + lv(189, 244), "Tarif: H1Y", T)
add("rule", "Tariff letter B: married / registered partnership and the partner is not employed and receives no replacement income (partnerEmployed = \"Nein\").",
    [q("civilStatus"), q("partnerEmployed")] + lv(60, 88, 292), "**partnerEmployed** = “Nein” ... **Tarif: B0Y**", T)
add("rule", "Tariff letter C: married / registered partnership and the partner is employed or receives replacement income (partnerEmployed = \"Ja\").",
    [q("civilStatus"), q("partnerEmployed")] + lv(47, 84, 219), "**partnerEmployed** = “Ja” ... **Tarif: C0Y**", T)
add("rule", "Tariff letter G: income type Ersatzeinkünfte (no digit, no Y/N suffix), unless a Germany-specific Q or Liechtenstein no-liability result applies.",
    [q("incomeType")] + lv(5, 18, 54, 55, 103, 67), "**incomeType** = “Ersatzeinkünfte” - **centerOfLife__residenceInSwitzerland** = “Ja” → **Tarif: G**", T)
add("rule", "Tariff suffix Y when confession is \"röm.-kath., christ.-kath., evang.-ref.\", N when \"Keine oder andere\" (Erwerbseinkommen only).",
    [q("religiousAffiliation")] + lv(31, 35, 47, 84), "Tarif: A0Y ... Tarif: A0N", T)
add("rule", "Tariff digit: 0 when no child counts for the tariff (no children, or the child answers do not qualify), 1 when one child counts.",
    [q("withChildren"), q("child-N__childGroup")] + lv(31, 63, 189, 219), "Tarif: C0Y ... Tarif: C1Y", T,
    note="Only one child was crawled; higher digits for several children are not observed.")

# Germany
DE = [q("centerOfLife__country"), q("centerOfLife__dailyReturnToGermany")]
add("rule", "Resident of Germany who returns daily and has provided a certificate of residence (gre1_gre2 = \"Ja\"): Germany-specific tariff letter (L/M/N/P, Q for Ersatzeinkünfte).",
    DE + [q("centerOfLife__gre1_gre2")] + lv(207, 212, 304, 346, 439, 451, 52),
    "**centerOfLife__gre1_gre2** = “Ja” → **Tarif: L0Y**", T)
add("rule", "Resident of Germany who returns daily but has not provided a certificate of residence (gre1_gre2 = \"Nein\"): standard tariff (A/B/C/H, G), as for a Swiss resident.",
    DE + [q("centerOfLife__gre1_gre2")] + lv(205, 213, 305, 347, 440, 452, 54),
    "**centerOfLife__gre1_gre2** = “Nein” → **Tarif: A0Y**", T)
add("rule", "Resident of Germany who does not return daily and for whom daily return is not reasonable (100 km or more): standard tariff.",
    DE + [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable")] + lv(203, 215, 301, 339, 442, 454, 55),
    "**centerOfLife__dailyReturnToCountryOfResidenceReasonable** = “Nein” → **Tarif: A0Y**", T)
add("rule", "Resident of Germany who does not return daily, daily return is reasonable, and proof of more than 60 non-return days is provided (gre3 = \"Ja\"): standard tariff.",
    DE + [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable"), q("centerOfLife__gre3")] + lv(348, 357, 493, 549, 677, 681, 103),
    "**centerOfLife__gre3** = “Ja” → **Tarif: A0Y**", T)
add("rule", "Resident of Germany who does not return daily, daily return is reasonable, and no proof of more than 60 non-return days (gre3 = \"Nein\"): Germany-specific tariff letter (L/M/N/P, Q).",
    DE + [q("centerOfLife__dailyReturnToCountryOfResidenceReasonable"), q("centerOfLife__gre3")] + lv(349, 356, 495, 550, 678, 682, 104),
    "**centerOfLife__gre3** = “Nein” → **Tarif: L0Y**", T)
for a, b, la, lb, desc in [("A", "L", 31, 207, "single without counted child"), ("B", "M", 60, 346, "married, partner not employed"),
                           ("C", "N", 47, 304, "married, partner employed"), ("H", "P", 189, 788, "single with counted child"),
                           ("G", "Q", 5, 52, "Ersatzeinkünfte")]:
    qa = f"Tarif: {a}0Y" if a not in "HG" else (f"Tarif: {a}1Y" if a == "H" else "Tarif: G")
    qb = f"Tarif: {b}0Y" if b not in "PQ" else (f"Tarif: {b}1Y" if b == "P" else "Tarif: Q")
    add("rule", f"Where the Germany-specific tariff applies, letter {a} ({desc}) is replaced by {b}; digit and Y/N suffix stay the same.",
        DE + lv(la, lb), f"{qa} ... {qb}", T, confidence="medium",
        note="Mapping observed by comparing end states that differ only in the residence answers; the source does not state the mapping.")

# ================= RULES: which child counts (Swiss resident, röm.-kath.; same pattern elsewhere) =================
CH_NOTE = "Observed on end states with main residence in Switzerland; the same child answers give the same digit for other residences. " + CRAWL_NOTE
CG, SH = q("child-N__childGroup"), q("child-N__childInSameHousehold")
def crule(stmt, refs, leaves, quote, conf="medium"):
    add("rule", stmt, [CG] + refs + lv(*leaves), quote, T, confidence=conf, note=CH_NOTE)
crule("Child group \"weder noch\": the child does not count (tariff digit 0).", [], [63, 76], "Tarif: A0Y ... Tarif: C0Y")
crule("Minor child in the same household with sole custody (\"Alleiniges Sorgerecht\"): the child counts (single: H1, married: B1/C1).",
      [SH, q("child-N__parentalCareCustody")], [189, 219], "Tarif: H1Y ... Tarif: C1Y")
crule("Married, minor child in the same household, shared custody, common household with the other parent: the child counts (C1/B1).",
      [SH, q("child-N__parentalCareCustody"), q("child-N__household")], [358], "Tarif: C1Y")
crule("Single, minor child in the same household, shared custody, common household with the other parent: the child counts (H1) only if the person liable to source tax is the main financial contributor; if the other parent is, A0.",
      [SH, q("child-N__parentalCareCustody"), q("child-N__household"), q("child-N__mainFinancialContributor")], [512, 513], "Tarif: H1Y ... Tarif: A0Y")
crule("Minor child in the same household, shared custody, no common household with the other parent, no alternating care: single gets H1 (child counts), married gets C0/B0 (child does not count).",
      [SH, q("child-N__parentalCareCustody"), q("child-N__household"), q("child-N__alternatingCustody"), q("civilStatus")], [518, 566], "Tarif: H1Y ... Tarif: C0Y")
crule("Minor child in the same household, shared custody, no common household with the other parent, alternating care: the child counts only if the person liable to source tax is the main financial contributor (H1/C1), otherwise not (A0/C0).",
      [SH, q("child-N__alternatingCustody"), q("child-N__mainFinancialContributor")], [765, 761, 833, 831], "Tarif: H1Y ... Tarif: A0Y")
crule("Single, minor child not in the same household: no parental custody, or custody without alternating care, gives A0 (child does not count).",
      [SH, q("child-N__parentalCare"), q("child-N__alternatingCustody")], [186, 320], "Tarif: A0Y")
crule("Single, minor child not in the same household, parental custody and alternating care: H1 if the person liable to source tax is the main financial contributor, A0 if the other parent is.",
      [SH, q("child-N__parentalCare"), q("child-N__alternatingCustody"), q("child-N__mainFinancialContributor")], [519, 522], "Tarif: H1Y ... Tarif: A0Y")
crule("Married, minor child not in the same household: no shared custody, or shared custody without alternating care, gives digit 0 (child does not count).",
      [SH, q("child-N__custody"), q("child-N__alternatingCustody")], [224, 366], "Tarif: C0Y")
crule("Married, minor child not in the same household, shared custody and alternating care: digit 1 if the person liable to source tax is the main financial contributor, 0 if the other parent is.",
      [SH, q("child-N__custody"), q("child-N__alternatingCustody"), q("child-N__mainFinancialContributor")], [570, 572], "Tarif: C1Y ... Tarif: C0Y")
crule("Child of age in first education not in the same household: counts if mainly (more than 50%) supported; single persons then get A1 (not H1), married B1/C1. If not mainly supported: digit 0.",
      [SH, q("child-N__financiallySupported")], [190, 306, 192, 232], "Tarif: A1Y ... Tarif: B1Y ... Tarif: A0Y")
crule("Child of age in first education in the same household, no common household with the other parent: counts if mainly supported (single: H1), otherwise digit 0.",
      [SH, q("child-N__household"), q("child-N__financiallySupported")], [340, 344, 375], "Tarif: H1Y ... Tarif: A0Y ... Tarif: C0Y")
crule("Child of age in first education in the same household with a common household with the other parent: married persons get digit 1 (C1/B1); single persons get H1 if they are the main financial contributor, A0 if the other parent is.",
      [SH, q("child-N__household"), q("child-N__mainFinancialContributor")], [225, 333, 331], "Tarif: C1Y ... Tarif: H1Y ... Tarif: A0Y")

# ---------------- coverage ----------------
cat = json.load(open(f"{ROOT}/sources/S1-zh-calculator/catalog.json"))
coverage = []
for qq in cat["questions"]:
    u = f"S1:{qq['name']}"
    ids = [cl["id"] for cl in claims if u in cl["evidence"]]
    coverage.append({"unit": u, "claims": ids} if ids else {"unit": u, "claims": [], "no_claim_reason": "TODO"})

doc = {"source": "S1",
       "source_snapshot": "bundle main.872e860cd29e72f392d0.js, crawled 2026-12-05T14:53:41.205Z (1912 states, 1010 end states)",
       "claims": claims, "coverage": coverage}
hdr = ("# Stage 1 claims for S1 (Zurich withholding-tax tariff calculator, exhaustive crawl).\n"
       "# Inputs: sources/S1-zh-calculator/questions.md, tree.md, outcomes.md (catalog.json used to read per-leaf answer paths).\n"
       "# Rule claims marked confidence: medium are computed over all crawled end states rather than read from one tree line.\n")
open(f"{ROOT}/work/01-claims/S1.yaml", "w").write(hdr + yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=110))
import collections
print(len(claims), collections.Counter(c["kind"] for c in claims))
