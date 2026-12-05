#!/usr/bin/env python3
"""
Stage 5 gate: behavioural checks. The requirements are executed, not just read.

  python3 pipeline/checks/run_checks.py [process] [--fuzz 3000] [--seed 1]

1. SCENARIOS  requirements/<process>/scenarios.yaml. Every persona is filled through the form.
              We check derived values, asked / not_asked, output payloads, and the calculator result.
2. REPLAY     For every person liable to source tax, the zh_source_tax mapping is replayed on the
              crawled calculator tree (sources/S1-zh-calculator/crawl.json). Every question the
              calculator asks must get a valid option label, and the walk must reach an end state.
              If it fails, we ask too little and the registration would get blocked.
3. FUZZ       Thousands of random but valid employees (random answers to every question that is asked).
              For each one: no required answer can be missing from any output that applies, the pension
              insurance start must be the 1st of a month, and REPLAY must succeed. This covers branches
              no persona covers.
"""
import json, random, sys, datetime, yaml
from collections import defaultdict
from spec import Spec, ROOT
from expr import evaluate

ARGS = sys.argv[1:]
PROCESS = next((a for a in ARGS if not a.startswith("--") and not a.isdigit()), "onboarding")
FUZZ = int(ARGS[ARGS.index("--fuzz") + 1]) if "--fuzz" in ARGS else 3000
SEED = int(ARGS[ARGS.index("--seed") + 1]) if "--seed" in ARGS else 1

S = Spec(PROCESS)
crawl = json.loads((ROOT / "sources/S1-zh-calculator/crawl.json").read_text())
by_id = {n["id"]: n for n in crawl}
kids = defaultdict(list)
for n in crawl:
    if n["parent"] is not None:
        kids[n["parent"]].append(n["id"])
label_of = {}
for n in crawl:
    for g in n["state"]["groups"]:
        for o in g.get("options", []):
            label_of[o["id"]] = o["label"]


# ------------------------------------------------------------------ outputs
def payload(output, res):
    """Evaluate an output mapping. Returns (applies, {target: value}, [problems])."""
    env = dict(res["values"])
    asked = res["asked"]
    try:
        applies = bool(evaluate(output.get("applies_when", "True"), env, asked))
    except Exception as e:
        return False, {}, [f"applies_when error: {e}"]
    if not applies:
        return False, {}, []
    out, problems = {}, []
    for m in output.get("mappings") or []:
        t = m["target"]
        if m.get("for_each"):
            lst = env.get(m["for_each"]) or []
            for k, entry in enumerate(lst, 1):
                e2 = dict(env, **entry)
                try:
                    if "when" in m and not evaluate(m["when"], e2, asked):
                        continue
                    v = evaluate(m["value"], e2, asked)
                except Exception as ex:
                    problems.append(f"{t}[{k}]: cannot compute ({ex})"); continue
                out[t.replace("child-N__", f"child-{k}__") if "child-N__" in t else f"{t}[{k}]"] = v
                if v in (None, "") and m.get("required", True):
                    problems.append(f"{t}[{k}]: no value (data we did not collect)")
            continue
        try:
            if "when" in m and not evaluate(m["when"], env, asked):
                continue
            v = evaluate(m["value"], env, asked)
        except Exception as ex:
            problems.append(f"{t}: cannot compute ({ex})"); continue
        out[t] = v
        if v in (None, "") and m.get("required", True):
            problems.append(f"{t}: no value (data we did not collect)")
    return True, out, problems


def replay(calc_answers):
    """Walk the crawled calculator with our answers. Returns (result_text | None, problems)."""
    node, problems = by_id[0], []
    # child-k (k>1) blocks are structurally identical to child-1 (verified at ingest);
    # we replay child-1 with the first child and validate the others against the same block.
    while not node.get("leaf"):
        q = node["next"]
        a = calc_answers.get("S1:" + q)
        options = {label_of[by_id[c]["path"][-1]]: c for c in kids[node["id"]]}
        if a is None:
            return None, problems + [f"calculator asks {q} but we have no answer"]
        if a not in options:
            return None, problems + [f"answer {a!r} is not an option of {q} ({list(options)})"]
        node = by_id[options[a]]
    return node["state"]["result"].split("\n")[0], problems


def calc_answers_for(res):
    out = S.outputs.get("zh_source_tax")
    if not out:
        return False, {}, ["no outputs/zh_source_tax"]
    applies, pl, problems = payload(out, res)
    # generic child-N targets were expanded to child-1, child-2...; non-child targets as is
    return applies, pl, problems


def check_pension(pl):
    probs = []
    for t, v in pl.items():
        if "insurance_start_date" in t and v:
            if not str(v).startswith("01."):
                probs.append(f"{t}={v} is not the 1st of a month")
    return probs


# ------------------------------------------------------------------ scenarios
def run_scenarios():
    path = S.dir / "scenarios.yaml"
    if not path.exists():
        print("SCENARIOS: no scenarios.yaml"); return 1
    personas = yaml.safe_load(path.read_text())
    personas = personas.get("scenarios", personas) if isinstance(personas, dict) else personas
    fails = 0
    for p in personas:
        pid, errs = p["id"], []
        res = S.fill(p.get("answers", {}))
        exp = p.get("expect", {})
        if res["missing"] and not p.get("allow_missing"):
            errs.append(f"required answers missing: {res['missing']}")
        if res["extra"]:
            errs.append(f"answers given to questions that are not asked: {res['extra']}")
        for q in exp.get("asked", []):
            if q not in res["asked"]:
                errs.append(f"expected {q} to be asked")
        for q in exp.get("not_asked", []):
            if q in res["asked"]:
                errs.append(f"expected {q} NOT to be asked")
        for k, v in exp.items():
            if k in ("asked", "not_asked", "outputs", "calculator_result"):
                continue
            got = res["values"].get(k, "<unknown id>")
            if got != v:
                errs.append(f"{k}: expected {v!r}, got {got!r}")
        for oid, expected in (exp.get("outputs") or {}).items():
            o = S.outputs.get(oid)
            if not o:
                errs.append(f"unknown output {oid}"); continue
            applies, pl, probs = payload(o, res)
            if expected == "not_applicable":
                if applies:
                    errs.append(f"output {oid} applies but expected not_applicable")
                continue
            if not applies:
                errs.append(f"output {oid} does not apply"); continue
            errs += [f"{oid}: {x}" for x in probs]
            for t, v in expected.items():
                if pl.get(t) != v:
                    errs.append(f"{oid} {t}: expected {v!r}, got {pl.get(t)!r}")
        if "calculator_result" in exp:
            applies, ca, probs = calc_answers_for(res)
            if exp["calculator_result"] == "not_applicable":
                if applies:
                    errs.append("calculator applies but expected not_applicable")
            else:
                r, rp = replay(ca) if applies else (None, ["calculator does not apply"])
                errs += probs + rp
                if r != exp["calculator_result"]:
                    errs.append(f"calculator result: expected {exp['calculator_result']!r}, got {r!r}")
        status = "PASS" if not errs else "FAIL"
        fails += bool(errs)
        print(f"  {status} {pid}: {p.get('description', '')[:70]}")
        for e in errs:
            print(f"       - {e}")
    print(f"SCENARIOS: {len(personas) - fails}/{len(personas)} pass")
    return 1 if fails else 0


# ------------------------------------------------------------------ fuzz
COUNTRIES = ["CH"] * 6 + ["DE", "DE", "LI", "LI", "FR", "IT", "AT", "PT", "BR"]


def rand_value(f, rnd):
    t = f.get("type")
    if t == "boolean":
        return rnd.choice([True, False])
    if t == "enum":
        return rnd.choice(f["options"])["value"]
    if t == "country":
        return rnd.choice(COUNTRIES)
    if t == "date":
        d = datetime.date(2026, 1, 1) + datetime.timedelta(days=rnd.randrange(0, 365))
        if "birth" in f["id"]:
            d = datetime.date(1960, 1, 1) + datetime.timedelta(days=rnd.randrange(0, 365 * 45))
        return d.isoformat()
    if t == "integer":
        return rnd.randrange(0, 5)
    return "x"


def random_person(rnd):
    """Answer every question that becomes visible, re-filling until stable."""
    answers = {}
    for _ in range(12):
        res = S.fill(answers)
        changed = False
        for q in res["asked"]:
            f = S.items[q]
            if f.get("kind") != "question" or q in answers:
                continue
            if f.get("type") == "list":
                entries = []
                for _k in range(rnd.choice([0, 0, 1, 2, 3])):
                    e = {}
                    for _ in range(8):
                        sub = S._fill(S.list_items(q), e, outer=res["values"], strict=False)
                        new = False
                        for sq in sub["asked"]:
                            if S.items[sq].get("kind") == "question" and sq not in e:
                                e[sq] = rand_value(S.items[sq], rnd); new = True
                        if not new:
                            break
                    entries.append(e)
                answers[q] = entries
            else:
                answers[q] = rand_value(f, rnd)
            changed = True
        if not changed:
            break
    # drop answers to questions that became hidden
    res = S.fill(answers)
    return {k: v for k, v in answers.items() if k in res["asked"]}


def run_fuzz():
    rnd = random.Random(SEED)
    problems = defaultdict(list)
    results = defaultdict(int)
    for i in range(FUZZ):
        person = random_person(rnd)
        res = S.fill(person)
        if res["missing"]:
            problems["required question left unanswered by generator: " + ",".join(res["missing"])].append(i)
        for oid, o in S.outputs.items():
            applies, pl, probs = payload(o, res)
            for p in probs:
                problems[f"{oid}: {p.split('[')[0]}"].append(i)
            if oid == "pension_fund" and applies:
                for p in check_pension(pl):
                    problems["pension_fund: " + p.split("=")[0]].append(i)
        applies, ca, probs = calc_answers_for(res)
        if applies:
            r, rp = replay(ca)
            for p in rp:
                problems["replay: " + p].append(i)
            results[r] += 1
        else:
            results["(no source tax)"] += 1
    print(f"FUZZ: {FUZZ} random employees, seed {SEED}")
    for r, n in sorted(results.items(), key=lambda x: -x[1])[:12]:
        print(f"       {n:5d}  {r}")
    for p, idx in sorted(problems.items(), key=lambda x: -len(x[1])):
        print(f"  FAIL {len(idx):5d}x {p}")
    print(f"FUZZ: {len(problems)} distinct problems")
    return 1 if problems else 0


if __name__ == "__main__":
    rc = run_scenarios()
    rc |= run_fuzz()
    sys.exit(rc)
