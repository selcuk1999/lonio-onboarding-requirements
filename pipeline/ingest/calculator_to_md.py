#!/usr/bin/env python3
"""
Stage 0 — INGEST, Source S1, step 2: crawl.json -> citable Markdown.

Deterministic. Produces:
  sources/S1-zh-calculator/catalog.json   questions, options, leaves (machine-readable)
  sources/S1-zh-calculator/questions.md   one entry per question: section, text, options,
                                          and the condition under which it is shown
                                          (derived from the crawl and minimised)
  sources/S1-zh-calculator/tree.md        the decision tree; the per-child block is printed once
  sources/S1-zh-calculator/outcomes.md    every distinct result and the answers that lead to it

"Shown when" is computed, not guessed: for every node where a question is the next
unanswered one, we take the answers on the path to it, then merge contexts that differ only
in one question whose every option is present (Quine-McCluskey style). Questions that do not
influence the condition drop out.
"""
import json, pathlib, itertools
from collections import defaultdict, OrderedDict

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "sources/S1-zh-calculator"
nodes = json.loads((D / "crawl.json").read_text())
by_id = {n["id"]: n for n in nodes}

# ---- question catalogue -------------------------------------------------------
questions = OrderedDict()
opt_label = {}  # option id -> (qname, label, value)
for n in nodes:
    for g in n["state"]["groups"]:
        if g.get("unsupported"):
            continue
        q = questions.setdefault(g["name"], {"name": g["name"], "section": g["section"], "title": g["title"],
                                             "component": g["component"], "options": [], "titles": set()})
        q["titles"].add(g["title"])
        for o in g["options"]:
            if o["id"] not in opt_label:
                opt_label[o["id"]] = (g["name"], o["label"], o["value"])
            if all(x["value"] != o["value"] for x in q["options"]):
                q["options"].append({"value": o["value"], "label": o["label"]})


def is_child(name):
    return name.startswith("child-")


def generic(name):
    """child-1__household -> child-N__household (per-child questions are the same for each child)"""
    return "child-N__" + name.split("__", 1)[1] if is_child(name) else name


def ctx_of(node):
    return {opt_label[i][0]: opt_label[i][1] for i in node["path"]}


# ---- shown-when ---------------------------------------------------------------
def minimise(contexts, domain):
    ctxs = {tuple(sorted(c.items())) for c in contexts}
    changed = True
    while changed:
        changed = False
        for var in sorted({k for c in ctxs for k, _ in c}):
            groups = defaultdict(set)
            for c in ctxs:
                d = dict(c)
                if var in d:
                    rest = tuple(sorted((k, v) for k, v in d.items() if k != var))
                    groups[rest].add(d[var])
            for rest, vals in groups.items():
                if vals >= set(domain[var]):
                    ctxs = {c for c in ctxs if not (dict(c).get(var) is not None and
                                                    tuple(sorted((k, v) for k, v in c if k != var)) == rest)}
                    ctxs.add(rest)
                    changed = True
        # drop contexts subsumed by a more general one
        gen = set(ctxs)
        for a, b in itertools.permutations(list(ctxs), 2):
            if set(a) < set(b) and b in gen:
                gen.discard(b)
        if gen != ctxs:
            ctxs, changed = gen, True
    return [dict(c) for c in sorted(ctxs, key=lambda c: (len(c), c))]


domain = {name: [o["label"] for o in q["options"]] for name, q in questions.items()}
first_asked = defaultdict(list)
for n in nodes:
    if n.get("next"):
        c = ctx_of(n)
        if is_child(n["next"]):
            # condition of a per-child question: answers about that same child, plus the answers
            # about the person (e.g. civil status changes the child block). Answers about other
            # children are dropped. Minimisation removes person answers that do not matter.
            prefix = n["next"].split("__")[0] + "__"
            c = {k: v for k, v in c.items() if k.startswith(prefix) or not is_child(k)}
        first_asked[generic(n["next"])].append(c)

gq = OrderedDict()
for name, q in questions.items():
    g = generic(name)
    if g not in gq:
        gq[g] = dict(q, name=g)
gdomain = {generic(k): v for k, v in domain.items()}


def fmt_ctx(c):
    if not c:
        return "always (once the preceding questions are answered)"
    return " AND ".join(f"`{generic(k)}` = “{v}”" for k, v in sorted(c.items(), key=lambda kv: list(questions).index(kv[0]) if kv[0] in questions else 0))


def gctx(c):
    return {generic(k): v for k, v in c.items()}


shown_when = {}
for g, ctxs in first_asked.items():
    shown_when[g] = minimise([gctx(c) for c in ctxs], gdomain)

# ---- leaves -------------------------------------------------------------------
leaves = []
for n in nodes:
    if n.get("leaf"):
        leaves.append({"id": n["id"], "result": n["state"]["result"].replace("\n\n", " / ").replace("\n", " / "),
                       "answers": [(opt_label[i][0], opt_label[i][1]) for i in n["path"]]})

# ---- write catalog ------------------------------------------------------------
catalog = {"questions": [{"name": g, "section": q["section"], "title": q["title"],
                          "title_variants": sorted(q["titles"]), "component": q["component"],
                          "options": q["options"], "shown_when": shown_when.get(g, [])}
                         for g, q in gq.items()],
           "leaves": leaves, "nodes": [n["id"] for n in nodes]}
(D / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=1))

meta = json.loads((D / "snapshot.meta").read_text())
md = ["# S1 — Zürich source-tax calculator: question catalogue", "",
      "Generated by `pipeline/ingest/calculator_to_md.py` from `crawl.json`. Do not edit by hand.", "",
      f"Crawled {meta['crawled_at']} · bundle `{meta['bundle']}` · {meta['nodes']} states · {meta['leaves']} end states.", "",
      "Cite a question as `S1:<name>`. Per-child questions are written `child-N__...`; the calculator",
      "numbers them child-1, child-2, ... (one block per child, added with “Ein weiteres Kind erfassen”).", ""]
for g, q in gq.items():
    md += [f"## `{g}`", "",
           f"- **Section:** {q['section'] or '(top)'}",
           f"- **Question (verbatim):** {q['title']}" + ("" if len(q["titles"]) == 1 else
                                                       "  \n  Variants: " + " · ".join(f"“{t}”" for t in sorted(q["titles"]))),
           "- **Options (verbatim, complete):** " + " · ".join(f"“{o['label']}”" for o in q["options"]),
           "- **Shown when** (computed from the crawl):"]
    sw = shown_when.get(g, [])
    if not sw:
        md += ["  - never reached in the crawl"]
    for c in sw:
        md += [f"  - {fmt_ctx(c)}"]
    md += [""]
(D / "questions.md").write_text("\n".join(md))

# ---- tree ---------------------------------------------------------------------
children = defaultdict(list)
for n in nodes:
    if n["parent"] is not None:
        children[n["parent"]].append(n["id"])

out = ["# S1 — Zürich source-tax calculator: decision tree", "",
       "Generated by `pipeline/ingest/calculator_to_md.py`. Each line: answer given → next question, or → result.",
       "The per-child block is printed once at the end (`[CHILD BLOCK]`). Node ids are `S1:node:<n>`, end states `S1:leaf:<n>`.", ""]
child_block_roots = []


def render(nid, depth):
    n = by_id[nid]
    if n.get("leaf"):
        return
    if is_child(n["next"]) and n["next"].endswith("childGroup") and n["next"].startswith("child-1"):
        child_block_roots.append(nid)
        res = sorted({by_id[l]["state"]["result"].split("\n")[0] for l in descendants_leaves(nid)})
        out.append("  " * depth + f"- [CHILD BLOCK] (node {nid}) → results: " + ", ".join(res))
        return
    q = questions[n["next"]]
    for cid in children[nid]:
        c = by_id[cid]
        ans = opt_label[c["path"][-1]][1]
        line = "  " * depth + f"- **{generic(n['next'])}** = “{ans}”"
        if c.get("leaf"):
            line += f" → **{c['state']['result'].splitlines()[0]}**" + (" (" + " / ".join(l for l in c['state']['result'].splitlines()[1:] if l.strip()) + ")" if len(c['state']['result'].splitlines()) > 1 else "") + f" `leaf:{cid}`"
        out.append(line)
        render(cid, depth + 1)


def descendants_leaves(nid):
    st, res = [nid], []
    while st:
        x = st.pop()
        if by_id[x].get("leaf"):
            res.append(x)
        st += children[x]
    return res


render(0, 0)

# child block: render once from the first root, and verify every occurrence has the same question structure
def shape(nid):
    n = by_id[nid]
    if n.get("leaf") or not is_child(n.get("next", "")):
        return "END"
    return (generic(n["next"]), tuple(shape(c) for c in children[nid]))


if child_block_roots:
    shapes = {shape(r) for r in child_block_roots}
    out += ["", "## [CHILD BLOCK]", "",
            f"Occurs {len(child_block_roots)} times in the tree. Identical question structure in every occurrence: "
            f"**{'yes' if len(shapes) == 1 else 'NO — ' + str(len(shapes)) + ' variants'}**.", ""]

    def render_child(nid, depth):
        n = by_id[nid]
        if n.get("leaf") or not is_child(n.get("next", "")):
            return
        for cid in children[nid]:
            c = by_id[cid]
            ans = opt_label[c["path"][-1]][1]
            tail = ""
            if c.get("leaf") or not is_child(c.get("next", "")):
                tail = " → end of child block"
            out.append("  " * depth + f"- **{generic(n['next'])}** = “{ans}”{tail}")
            render_child(cid, depth + 1)
    render_child(child_block_roots[0], 0)
(D / "tree.md").write_text("\n".join(out) + "\n")

# ---- outcomes -----------------------------------------------------------------
by_res = defaultdict(list)
for l in leaves:
    by_res[l["result"]].append(l)
o = ["# S1 — Zürich source-tax calculator: outcomes", "",
     "Generated. Every distinct result, how many end states lead to it, and one example path.", ""]
for r, ls in sorted(by_res.items()):
    ex = ls[0]
    o += [f"## {r}", "", f"- End states: {len(ls)} (e.g. `S1:leaf:{ex['id']}`)",
          "- Example path: " + " → ".join(f"{generic(q)}=“{a}”" for q, a in ex["answers"]), ""]
(D / "outcomes.md").write_text("\n".join(o))
print(f"{len(gq)} questions, {len(leaves)} leaves, {len(by_res)} distinct results, child blocks: {len(child_block_roots)}")

# ---- leaves: every end state, citable (S1:leaf:<n>) -------------------------------
L = ["# S1 — Zürich source-tax calculator: all end states", "",
     "Generated. One line per end state: `S1:leaf:<n>` · the answers that lead to it · the result.",
     "Use this to cite a result that depends on per-child answers (tree.md prints the child block once).", ""]
for l in leaves:
    L.append(f"- `leaf:{l['id']}` · " + " → ".join(f"{q}=“{a}”" for q, a in l["answers"]) + f" ⇒ **{l['result']}**")
(D / "leaves.md").write_text("\n".join(L) + "\n")
