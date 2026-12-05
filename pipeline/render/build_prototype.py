#!/usr/bin/env python3
"""
Build a clickable prototype of the questionnaire, generated ONLY from requirements/<process>/
(plus the crawled calculator tree, to show the live tariff result).

Every condition, computed value and mapping in the requirements is compiled from the
expression language (SPEC_FORMAT §3) to JavaScript, so the page runs exactly the logic of the
requirements files: if the page behaves wrongly, the requirements are wrong.

  python3 pipeline/render/build_prototype.py [process]
  -> prototype/index.html (single self-contained file, open it in any browser)
"""
import ast, json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "checks"))
import yaml
from spec import Spec, ROOT
from expr import parse

PROCESS = sys.argv[1] if len(sys.argv) > 1 else "onboarding"
S = Spec(PROCESS)

# ------------------------------------------------------------------ expression -> JS
CMP = {ast.Eq: "EQ", ast.NotEq: "NE", ast.Lt: "LT", ast.LtE: "LE", ast.Gt: "GT", ast.GtE: "GE",
       ast.In: "IN", ast.NotIn: "NIN", ast.Is: "EQ", ast.IsNot: "NE"}


def js(n):
    if isinstance(n, ast.Expression):
        return js(n.body)
    if isinstance(n, ast.BoolOp):
        f = "AND" if isinstance(n.op, ast.And) else "OR"
        return f + "(" + ", ".join(f"() => ({js(v)})" for v in n.values) + ")"
    if isinstance(n, ast.UnaryOp):
        return f"!T({js(n.operand)})"
    if isinstance(n, ast.Compare):
        parts, left = [], n.left
        for op, right in zip(n.ops, n.comparators):
            parts.append(f"{CMP[type(op)]}({js(left)}, {js(right)})")
            left = right
        return "(" + " && ".join(parts) + ")"
    if isinstance(n, ast.Name):
        return f"V({json.dumps(n.id)})"
    if isinstance(n, ast.Constant):
        return json.dumps(n.value)
    if isinstance(n, (ast.Tuple, ast.List)):
        return "[" + ", ".join(js(e) for e in n.elts) + "]"
    if isinstance(n, ast.Dict):
        return "({" + ", ".join(f"{json.dumps(k.value)}: {js(v)}" for k, v in zip(n.keys, n.values)) + "})"
    if isinstance(n, ast.Subscript):
        return f"GET({js(n.value)}, {js(n.slice)})"
    if isinstance(n, ast.IfExp):
        return f"(T({js(n.test)}) ? ({js(n.body)}) : ({js(n.orelse)}))"
    if isinstance(n, ast.BinOp):
        return f"{'ADD' if isinstance(n.op, ast.Add) else 'SUB'}({js(n.left)}, {js(n.right)})"
    if isinstance(n, ast.Call):
        name = n.func.id
        if name == "asked":
            return f"ASKED({json.dumps(n.args[0].id)})"
        return f"F.{name}(" + ", ".join(js(a) for a in n.args) + ")"
    raise ValueError(f"cannot compile {ast.dump(n)}")


EXPRS = {}


def compile_expr(src):
    src = "True" if src is None else str(src)
    if src not in EXPRS:
        EXPRS[src] = f"(V, ASKED) => ({js(parse(src))})"
    return src


# ------------------------------------------------------------------ data
def body_sections(body):
    out = {}
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", body, re.S | re.M):
        out[m.group(1).strip()] = m.group(2).strip()
    return out


items = {}
for iid, f in S.items.items():
    it = {k: f.get(k) for k in ("id", "kind", "step", "order", "label", "help", "type", "options", "format",
                                "item_fields", "parent_list", "used_by", "sources", "decisions", "open_questions")}
    for key in ("ask_when", "required_when"):  # spec.py defaults both to "true"
        if f.get("kind") in ("question", "notice"):
            it[key] = compile_expr(f.get(key, "true"))
    if f.get("compute") is not None:
        it["compute"] = compile_expr(f["compute"])
    it["doc"] = {k: v for k, v in body_sections(S.bodies[iid]).items()
                 if k in ("What", "When we ask", "When it is required", "Depends on", "Who needs it")}
    it["path"] = S.paths[iid].relative_to(ROOT).as_posix()
    items[iid] = it

steps = []
for s in S.process.get("steps", []):
    steps.append({"id": s["id"], "title": s.get("title", s["id"]), "show_when": compile_expr(s.get("show_when", "true")),
                  "purpose": s.get("purpose", "")})

outputs = {}
for oid, o in S.outputs.items():
    maps = []
    for m in o.get("mappings") or []:
        mm = {"target": m["target"], "value": compile_expr(m["value"]), "required": m.get("required", True),
              "for_each": m.get("for_each"), "question_de": m.get("question_de"), "note": m.get("note"),
              "sources": m.get("sources")}
        if "when" in m:
            mm["when"] = compile_expr(m["when"])
        maps.append(mm)
    outputs[oid] = {"id": oid, "applies_when": compile_expr(o.get("applies_when", "true")), "mappings": maps}

scen = yaml.safe_load((S.dir / "scenarios.yaml").read_text())
scen = scen.get("scenarios", scen) if isinstance(scen, dict) else scen

# compact calculator tree from the crawl (for the live result)
crawl = json.loads((ROOT / "sources/S1-zh-calculator/crawl.json").read_text())
label_of = {o["id"]: o["label"] for n in crawl for g in n["state"]["groups"] for o in g.get("options", [])}
kids = {}
for n in crawl:
    if n["parent"] is not None:
        kids.setdefault(n["parent"], []).append(n["id"])
by_id = {n["id"]: n for n in crawl}
tree = {}
for n in crawl:
    if n.get("leaf"):
        lines = [l.strip() for l in n["state"]["result"].splitlines() if l.strip()]
        tree[n["id"]] = {"r": lines[0], "n": " ".join(lines[1:])}  # r = first line, as run_checks.replay
    else:
        tree[n["id"]] = {"q": n["next"], "o": {label_of[by_id[c]["path"][-1]]: c for c in kids.get(n["id"], [])}}

countries = [("CH", "Switzerland"), ("DE", "Germany"), ("LI", "Liechtenstein"), ("AT", "Austria"), ("FR", "France"),
             ("IT", "Italy"), ("PT", "Portugal"), ("ES", "Spain"), ("NL", "Netherlands"), ("BE", "Belgium"),
             ("LU", "Luxembourg"), ("GB", "United Kingdom"), ("IE", "Ireland"), ("PL", "Poland"), ("CZ", "Czechia"),
             ("HU", "Hungary"), ("RO", "Romania"), ("HR", "Croatia"), ("RS", "Serbia"), ("XK", "Kosovo"),
             ("TR", "Türkiye"), ("US", "United States"), ("BR", "Brazil"), ("IN", "India"), ("CN", "China")]

lists = {i: S.ordered(S.list_items(i)) for i, f in S.items.items() if f.get("type") == "list"}
data = {"process": PROCESS, "items": items, "order": S.ordered(list(S.items)), "top": S.ordered(S.top_level()), "lists": lists, "steps": steps, "outputs": outputs,
        "scenarios": scen, "tree": tree, "countries": countries}

exprs_js = "const EXPR = {\n" + ",\n".join(f"  {json.dumps(k)}: {v}" for k, v in EXPRS.items()) + "\n};"

html = (pathlib.Path(__file__).parent / "prototype.template.html").read_text()
html = html.replace("/*__DATA__*/", "const DATA = " + json.dumps(data, ensure_ascii=False) + ";\n" + exprs_js)
out = ROOT / "prototype" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html)
print(f"prototype: {len(items)} items, {len(EXPRS)} compiled expressions, {len(scen)} scenarios, "
      f"{len(tree)} calculator states -> {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
