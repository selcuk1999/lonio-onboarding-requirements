#!/usr/bin/env python3
"""
Stage 5 gate: structural lint of a requirements package against pipeline/templates/SPEC_FORMAT.md.

  python3 pipeline/checks/lint.py [process]          (default: onboarding)

Checks (each failure names the file):
  format     front matter keys per kind, id == file name, types, options, body headings
  logic      expressions parse; every name exists; depends_on == names actually read; no cycles
  structure  steps exist; list questions and their item fields are consistent
  evidence   every source ref resolves; every D-/OQ- id exists; no item without source or decision
  outputs    every mapping target exists in the source; every calculator question is mapped or
             explicitly not mapped; mapped values are valid calculator options
  minimal    every question is read by something (an output, a derived value or a condition);
             a question nobody reads is personal data we should not collect
"""
import re, sys, json
from spec import Spec, ROOT
from expr import parse, names
from refs import Sources

KINDS = {"question", "derived", "notice"}
TYPES = {"string", "date", "boolean", "enum", "country", "integer", "list"}
CONSUMERS = {"pension_fund", "zh_source_tax", "hr_employer"}
HEADINGS = {
    "question": ["## What", "## When we ask", "## When it is required", "## Depends on", "## Who needs it"],
    "derived": ["## What", "## Depends on", "## Who needs it"],
    "notice": ["## What", "## When we ask"],
}


def entries(path, prefix):
    if not path.exists():
        return {}
    out = {}
    for m in re.finditer(rf"^###\s+({prefix}-\d\d)\b(.*?)(?=^###\s|\Z)", path.read_text(), re.S | re.M):
        out[m.group(1)] = m.group(2)
    return out


def main(process="onboarding"):
    S = Spec(process)
    src = Sources()
    E, W = [], []
    err = lambda where, msg: E.append(f"{where}: {msg}")

    decisions = entries(S.dir / "decisions.md", "D")
    oqs = entries(S.dir / "open-questions.md", "OQ")
    xs = entries(S.dir / "out-of-scope.md", "X")
    for oid, body in oqs.items():
        if "Interim behaviour" not in body:
            err("open-questions.md", f"{oid} has no 'Interim behaviour' (engineering would be blocked)")
    for did, body in decisions.items():
        for key in ("**Status:**", "**Context:**", "**Decision:**", "**Affects:**"):
            if key not in body:
                err("decisions.md", f"{did} missing {key}")
    for xid, body in xs.items():
        if "**Sources:**" not in body:
            err("out-of-scope.md", f"{xid} has no sources (proof that it was excluded)")

    steps = S.step_order()
    if not steps:
        err("process.md", "no `steps:` list in front matter")
    ids = set(S.items)

    def check_refs(where, refs):
        for r in refs or []:
            if r.startswith("D-"):
                if r not in decisions:
                    err(where, f"unknown decision {r}")
            elif not src.exists(r):
                err(where, f"source ref does not resolve: {r}")

    graph = {}
    for iid, f in S.items.items():
        where = str(S.paths[iid].relative_to(ROOT))
        k = f.get("kind")
        if f.get("id") != S.paths[iid].stem:
            err(where, f"id {f.get('id')!r} != file name")
        if k not in KINDS:
            err(where, f"kind {k!r} invalid"); continue
        req = {"question": ["step", "order", "label", "type", "ask_when", "required_when", "depends_on", "used_by"],
               "derived": ["type", "compute", "depends_on", "used_by"],
               "notice": ["step", "order", "label", "ask_when", "depends_on"]}[k]
        for key in req:
            if key not in f or f[key] is None:
                err(where, f"missing key '{key}'")
        if k != "notice" and f.get("type") not in TYPES:
            err(where, f"type {f.get('type')!r} invalid")
        if f.get("type") == "enum":
            opts = f.get("options") or []
            if not opts or not all(isinstance(o, dict) and "value" in o and "label" in o for o in opts):
                err(where, "enum needs options [{value, label}]")
        if f.get("type") == "list":
            for sub in f.get("item_fields") or []:
                if sub not in ids or S.items[sub].get("parent_list") != iid:
                    err(where, f"item field {sub} missing or has wrong parent_list")
        if f.get("step") and f["step"] not in steps:
            err(where, f"step {f['step']!r} not in process.md")
        if not f.get("sources") and not f.get("decisions"):
            err(where, "no sources and no decisions: unsupported requirement")
        check_refs(where, f.get("sources"))
        for d in f.get("decisions") or []:
            if d not in decisions:
                err(where, f"unknown decision {d}")
        for o in f.get("open_questions") or []:
            if o not in oqs:
                err(where, f"unknown open question {o}")
        for u in f.get("used_by") or []:
            if u not in CONSUMERS and u not in ids:
                err(where, f"used_by {u!r} is neither a consumer nor an item")
        # expressions
        scope = ids
        try:
            actual = S.depends_on_actual(iid)
        except (SyntaxError, ValueError) as e:
            err(where, f"expression error: {e}"); actual = set()
        unknown = actual - scope
        if unknown:
            err(where, f"expressions read unknown names {sorted(unknown)}")
        declared = set(f.get("depends_on") or [])
        if f.get("parent_list"):
            declared_ok = declared | {f["parent_list"]}
        else:
            declared_ok = declared
        if actual - declared_ok:
            err(where, f"depends_on is missing {sorted(actual - declared_ok)}")
        if declared - actual - {f.get("parent_list")}:
            W.append(f"{where}: depends_on lists {sorted(declared - actual)} that no expression reads (ok only if explained in the body)")
        graph[iid] = actual & ids
        # body
        body = S.bodies[iid]
        pos = -1
        for h in HEADINGS[k]:
            p = body.find(h)
            if p < 0:
                err(where, f"body missing heading '{h}'")
            elif p < pos:
                err(where, f"heading '{h}' out of order")
            pos = max(pos, p)

    # cycles (derived values only; ask_when chains are evaluated to a fixed point)
    derived_graph = {i: {d for d in g if S.kind(d) == "derived"} for i, g in graph.items() if S.kind(i) == "derived"}
    seen, stack = set(), set()

    def visit(n):
        if n in stack:
            err("derived", f"cycle through {n}"); return
        if n in seen:
            return
        stack.add(n)
        for m in derived_graph.get(n, ()):
            visit(m)
        stack.discard(n); seen.add(n)
    for n in derived_graph:
        visit(n)

    # outputs
    cat = json.loads((ROOT / "sources/S1-zh-calculator/catalog.json").read_text())
    s1opts = {q["name"]: [o["label"] for o in q["options"]] for q in cat["questions"]}
    read_by_outputs = set()
    for oid, o in S.outputs.items():
        where = str(S.paths["output:" + oid].relative_to(ROOT))
        for key in ("id", "consumer", "applies_when", "mappings"):
            if key not in o:
                err(where, f"missing key '{key}'")
        try:
            read_by_outputs |= names(str(o.get("applies_when", "True")))
        except Exception as e:
            err(where, f"applies_when: {e}")
        targets = set()
        for m in o.get("mappings") or []:
            t = m.get("target", "")
            targets.add(t)
            if t.startswith(("S1:", "S2:")) and not src.exists(t):
                err(where, f"target {t} does not exist in the source")
            check_refs(where, m.get("sources"))
            for key in ("value", "when"):
                if key in m:
                    try:
                        nm = names(str(m[key]))
                        read_by_outputs |= nm
                        loop = set(S.items[m["for_each"]].get("item_fields", [])) if m.get("for_each") in ids else set()
                        if nm - ids - loop:
                            err(where, f"{t}: {key} reads unknown names {sorted(nm - ids - loop)}")
                    except Exception as e:
                        err(where, f"{t}: {key}: {e}")
            if m.get("for_each"):
                read_by_outputs.add(m["for_each"])
            # option labels produced for the calculator are validated by run_checks.py (replay)
        if o.get("consumer") == "zh_source_tax":
            notm = {n.get("target") for n in o.get("not_mapped") or []}
            for q in s1opts:
                if f"S1:{q}" not in targets and f"S1:{q}" not in notm:
                    err(where, f"calculator question S1:{q} is neither mapped nor listed in not_mapped")

    # used_by must list every item that reads this one (reverse of depends_on); found by the cold-builder, round 2
    for iid, deps in graph.items():
        for d in deps:
            if d in S.items and iid not in (S.items[d].get("used_by") or []) and S.items[d].get("kind") != "notice":
                err(str(S.paths[d].relative_to(ROOT)), f"used_by is missing '{iid}' (it reads this item)")

    # minimal: every question must be read by something
    readers = set(read_by_outputs)
    for iid, f in S.items.items():
        readers |= graph.get(iid, set())
    for iid, f in S.items.items():
        if f.get("kind") == "question" and iid not in readers and not f.get("parent_list"):
            err(str(S.paths[iid].relative_to(ROOT)), "question is not read by any output, derived value or condition: do not collect it")
        if f.get("kind") == "question" and f.get("parent_list") and iid not in readers:
            err(str(S.paths[iid].relative_to(ROOT)), "list item question is not read by any output mapping")

    for w in W:
        print("WARN ", w)
    for e in E:
        print("ERROR", e)
    print(f"lint: {len(S.items)} items, {len(S.outputs)} outputs, {len(decisions)} decisions, "
          f"{len(oqs)} open questions, {len(xs)} exclusions -> {len(E)} errors, {len(W)} warnings")
    return 1 if E else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
