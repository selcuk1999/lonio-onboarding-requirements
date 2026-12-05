#!/usr/bin/env python3
"""
Stage 2 gate: every claim of every source is accounted for in the model.

  python3 pipeline/checks/check_model.py

Fails when a claim id from work/01-claims/*.yaml is missing in work/02-model/claim_map.yaml,
or maps to an id (concept / C- / G- / X- / D-) that is not defined in the model files.
"""
import re, sys, yaml, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
W = ROOT / "work"
claims = {}
for p in sorted((W / "01-claims").glob("*.yaml")):
    for c in yaml.safe_load(p.read_text()).get("claims") or []:
        claims[c["id"]] = c
mp = yaml.safe_load((W / "02-model/claim_map.yaml").read_text()) or {}
defined = set()
for f in ("conflicts.md", "gaps.md", "decisions-proposed.md", "exclusions.md"):
    p = W / "02-model" / f
    if p.exists():
        defined |= set(re.findall(r"^###\s+((?:C|G|D|X)-\d\d)\b", p.read_text(), re.M))
concepts_text = (W / "02-model/concepts.md").read_text() if (W / "02-model/concepts.md").exists() else ""
concepts = set(re.findall(r"`([a-z][a-z0-9_]+)`", concepts_text))
errs = []
for cid in claims:
    if cid not in mp:
        errs.append(f"claim {cid} is not mapped")
for cid, targets in mp.items():
    if cid not in claims:
        errs.append(f"claim_map has unknown claim {cid}")
    for t in targets if isinstance(targets, list) else [targets]:
        if t == "context":
            continue
        if re.match(r"^(C|G|D|X)-\d\d$", t):
            if t not in defined:
                errs.append(f"{cid} -> {t}: not defined in model files")
        elif t not in concepts:
            errs.append(f"{cid} -> {t}: concept not found in concepts.md (write ids in backticks)")
for e in errs:
    print("ERROR", e)
print(f"model: {len(claims)} claims, {len(mp)} mapped, {len(defined)} C/G/D/X entries -> {len(errs)} errors")
sys.exit(1 if errs else 0)
