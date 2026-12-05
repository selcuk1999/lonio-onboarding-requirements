#!/usr/bin/env python3
"""
Stage 1 gate: deterministic checks on an extractor's output.

  python3 pipeline/checks/check_claims.py work/01-claims/S3.yaml [...]

Fails (exit 1) when:
  - the file does not follow pipeline/templates/claims.template.yaml
  - a claim id is duplicated, a kind is unknown, a supersedes target does not exist
  - an evidence ref does not exist in the normalised source
  - a quote is not verbatim in the cited evidence          <- catches invented claims
  - a unit of the source is missing from `coverage`         <- catches silently skipped content
"""
import sys, yaml
from refs import Sources

KINDS = {"data_need", "option_list", "format", "condition", "rule", "requirement", "exclusion", "example", "unknown"}
WHO = {"hr_employer", "pension_fund", "zh_source_tax", "unknown"}


def check(path, S):
    errs, warns = [], []
    doc = yaml.safe_load(open(path))
    src = doc.get("source")
    claims = doc.get("claims") or []
    ids = [c.get("id") for c in claims]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        errs.append(f"duplicate claim ids: {sorted(dup)}")
    for c in claims:
        cid = c.get("id", "?")
        for k in ("id", "kind", "statement", "evidence", "quote", "who", "concept", "confidence"):
            if k not in c or c[k] in (None, "", []):
                errs.append(f"{cid}: missing '{k}'")
        if c.get("kind") not in KINDS:
            errs.append(f"{cid}: unknown kind {c.get('kind')!r}")
        if c.get("who") not in WHO:
            errs.append(f"{cid}: unknown who {c.get('who')!r}")
        for r in c.get("evidence") or []:
            if not S.exists(r):
                errs.append(f"{cid}: evidence ref does not exist: {r}")
        if c.get("quote") and c.get("evidence") and not S.quote_ok(c["quote"], c["evidence"]):
            errs.append(f"{cid}: quote not found verbatim in {c['evidence']}: {c['quote'][:80]!r}")
        for s in c.get("supersedes") or []:
            if s not in ids:
                errs.append(f"{cid}: supersedes unknown claim {s}")
    cov = {u.get("unit"): u for u in (doc.get("coverage") or [])}
    for unit in S.units_of(src):
        if unit not in cov:
            errs.append(f"coverage: unit {unit} not accounted for")
    for unit, u in cov.items():
        if not u.get("claims") and not u.get("no_claim_reason"):
            errs.append(f"coverage: {unit} has neither claims nor no_claim_reason")
        for cid in u.get("claims") or []:
            if cid not in ids:
                errs.append(f"coverage: {unit} lists unknown claim {cid}")
    return errs, warns, len(claims)


if __name__ == "__main__":
    S = Sources()
    bad = False
    for p in sys.argv[1:]:
        errs, warns, n = check(p, S)
        print(f"{p}: {n} claims, {len(errs)} errors")
        for e in errs:
            print("  ERROR", e)
        bad |= bool(errs)
    sys.exit(1 if bad else 0)
