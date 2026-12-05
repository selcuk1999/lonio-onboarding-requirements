#!/usr/bin/env python3
"""
Evidence for D-14, computed from the crawl (not read by an agent):
"A child who is neither a minor nor an adult in first education ('weder noch') gives the same
calculator result as having no children." For every end state with child-1 = 'weder noch', find the
end state with the same non-child answers and withChildren = 'Nein', and compare the results.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
cat = json.loads((ROOT / "sources/S1-zh-calculator/catalog.json").read_text())
key = lambda answers: tuple((q, a) for q, a in answers if not q.startswith("child-") and q != "withChildren")
no_child = {key(l["answers"]): l for l in cat["leaves"] if ("withChildren", "Nein") in [tuple(x) for x in l["answers"]]}
same = diff = missing = 0
for l in cat["leaves"]:
    if ("child-1__childGroup", "weder noch") in [tuple(x) for x in l["answers"]]:
        twin = no_child.get(key(l["answers"]))
        if not twin:
            missing += 1
        elif twin["result"] == l["result"]:
            same += 1
        else:
            diff += 1
            print(f"DIFFERENT leaf:{l['id']} {l['result']!r} vs no-child leaf:{twin['id']} {twin['result']!r}")
print(f"D-14 evidence: {same} 'weder noch' end states give the same result as no child, {diff} differ, {missing} without a twin")
