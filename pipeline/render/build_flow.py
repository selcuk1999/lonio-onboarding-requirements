#!/usr/bin/env python3
"""
Draw how the pipeline works and how a person goes through the onboarding form.

  python3 pipeline/render/build_flow.py  ->  docs/pipeline-flow.html (one file, offline)

The pipeline figures are drawn by hand (they describe the repository). The person routes are NOT:
for every persona in requirements/onboarding/scenarios.yaml the form is simulated with the same
engine as the checks (spec.py, run_checks.py), and the highlighted path, the questions asked and
the calculator result come from that simulation.
"""
import html, json, pathlib, sys
sys.argv = sys.argv[:1]  # run_checks parses argv at import
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "checks"))
import yaml
from spec import ROOT
import run_checks as RC

S = RC.S
esc = html.escape


# ------------------------------------------------------------------ tiny SVG kit
def wrap(text, width, size=12):
    per = max(6, int((width - 14) / (size * 0.56)))
    out = []
    for para in str(text).split("\n"):
        line = ""
        for w in para.split():
            if line and len(line) + 1 + len(w) > per:
                out.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        out.append(line)
    return out


def tlines(lines, cx, y0, size=12, lh=None, cls="", weight=None, anchor="middle"):
    lh = lh or size + 3
    fw = f' font-weight="{weight}"' if weight else ""
    return "".join(f'<text x="{cx}" y="{y0 + i * lh}" text-anchor="{anchor}" font-size="{size}"{fw} class="{cls}">{esc(l)}</text>'
                   for i, l in enumerate(lines))


def box(x, y, w, h, title, sub=None, cls="q", nid=None, size=12.5):
    t = wrap(title, w, size)
    s = wrap(sub, w, 11) if sub else []
    total = len(t) * (size + 3) + (len(s) * 13 + 3 if s else 0)
    y0 = y + (h - total) / 2 + size - 1
    body = tlines(t, x + w / 2, y0, size, weight=600)
    if s:
        body += tlines(s, x + w / 2, y0 + len(t) * (size + 3) + 2, 11, 13, "sub")
    ida = f' id="{nid}" data-n="{nid}"' if nid else ""
    return f'<g class="{cls}"{ida}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7"/>{body}</g>'


def diamond(cx, cy, w, h, text, cls="d", nid=None):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    t = wrap(text, w * 0.78, 11.5)
    y0 = cy - (len(t) * 14) / 2 + 11
    ida = f' id="{nid}" data-n="{nid}"' if nid else ""
    return f'<g class="{cls}"{ida}><polygon points="{pts}"/>{tlines(t, cx, y0, 11.5, 14, "", 600)}</g>'


def arrow(pts, label=None, lx=None, ly=None, eid=None, cls="e", anchor="middle"):
    p = " ".join(f"{a},{b}" for a, b in pts)
    ida = f' id="{eid}" data-e="{eid}"' if eid else ""
    lab = ""
    if label:
        if lx is None:
            (x1, y1), (x2, y2) = pts[-2], pts[-1]
            lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - 5
        lab = f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" font-size="11" class="lab">{esc(label)}</text>'
    return f'<g class="{cls}"{ida}><polyline points="{p}" fill="none" marker-end="url(#ah)"/>{lab}</g>'


def svg(w, h, body, label):
    defs = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" '
            f'xmlns="http://www.w3.org/2000/svg">{defs}{body}</svg>')


# ------------------------------------------------------------------ figure 1: the pipeline
STAGES = [
    ("0 · Ingest", "code", "scripts + vision agent",
     "Crawl the live calculator (1,912 states), split the meeting into 55 turns, transcribe 7 screenshots",
     "sources/S1–S3", "every unit has an id: S1:civilStatus, S2:P-05.…, S3:T-38",
     "snapshot.meta: fingerprint to detect change"),
    ("1 · Extract", "ai", "3 agents, 1 per source",
     "Write every fact as an atomic claim with a verbatim quote and who needs it",
     "work/01-claims", "197 claims", "check_claims.py: quotes verbatim, 100% of units covered"),
    ("2 · Reconcile", "ai", "1 agent",
     "Merge into one “ask once” data model; list conflicts and gaps; propose decisions",
     "work/02-model", "concepts, conflicts, gaps, proposals", "check_model.py: 197 / 197 claims accounted for"),
    ("3 · Decide", "human", "you",
     "Make the product calls the sources leave open (e.g. abroad = always liable)",
     "decisions.md", "22 decisions, 13 open questions with interim behaviour", "every proposal decided or made an open question"),
    ("4 · Generate", "ai", "1 agent",
     "Write one file per question / computed value, the steps, the hand-over mappings and test persons",
     "requirements/onboarding", "35 questions, 8 computed values, 3 receivers, 27 persons", "lint.py + run_checks.py"),
    ("5 · Verify", "both", "code + 3 reviewers",
     "Execute the requirements on persons; reviewers check evidence, buildability, privacy",
     "reports/", "evidence, cold-build, privacy", "0 unsupported · 0 blocking · 0 over-asked"),
]
WHO = {"code": "Code (no judgement)", "ai": "AI agent", "human": "Human", "both": "Code + AI"}


def fig_pipeline():
    T, W, X0, G = 60, 160, 200, 12
    b = []
    srcs = [("S1 · Zurich source-tax calculator", "live website"), ("S2 · Pension fund portal", "7 screenshots"),
            ("S3 · HR meeting", "PDF transcript")]
    for i, (t, s) in enumerate(srcs):
        y = T + 10 + i * 68
        b.append(box(20, y, 150, 56, t, s, "src"))
        b.append(arrow([(170, y + 28), (X0, T + 60 + i * 30)]))
    for i, (name, who, who_t, does, art, art_s, gate) in enumerate(STAGES):
        x = X0 + i * (W + G)
        cx = x + W / 2
        b.append(f'<g class="stage {who}"><rect x="{x}" y="{T}" width="{W}" height="196" rx="8"/>'
                 f'<text x="{cx}" y="{T + 24}" text-anchor="middle" font-size="15" font-weight="700">{esc(name)}</text>'
                 f'<rect class="chip" x="{x + 10}" y="{T + 34}" width="{W - 20}" height="22" rx="11"/>'
                 f'<text class="chipt" x="{cx}" y="{T + 49}" text-anchor="middle" font-size="11" font-weight="600">{esc(who_t)}</text>'
                 + tlines(wrap(does, W, 12), cx, T + 78, 12, 15) + "</g>")
        b.append(arrow([(cx, T + 196), (cx, T + 236)], "writes", cx + 6, T + 220, anchor="start"))
        b.append(box(x, T + 236, W, 66, art, art_s, "art", size=12))
        b.append(f'<line x1="{cx}" y1="{T + 302}" x2="{cx}" y2="{T + 322}" class="gl"/>')
        b.append(box(x + 4, T + 322, W - 8, 52, "✓ " + gate, None, "gate", size=11))
        if i < len(STAGES) - 1:
            b.append(arrow([(x + W, T + 262), (x + W + G + 14, T + 196)], None))
    # feedback loops
    x4, x3, x5 = X0 + 4 * (W + G) + W / 2, X0 + 3 * (W + G) + W / 2, X0 + 5 * (W + G) + W / 2
    b.append(arrow([(x5 - 20, T), (x5 - 20, T - 18), (x4 + 20, T - 18), (x4 + 20, T)], "findings: writer fixes, rerun",
                   (x4 + x5) / 2, T - 24, cls="e back"))
    b.append(arrow([(x5 + 20, T), (x5 + 20, T - 44), (x3, T - 44), (x3, T)], "changes what we ask? → the human decides",
                   (x3 + x5) / 2 + 20, T - 50, cls="e back"))
    return svg(1236, T + 384, "".join(b), "Pipeline: three sources flow through six stages, each writing an output that a gate checks before the next stage reads it")


# ------------------------------------------------------------------ figure 3: one person through the form
LANES = [  # y, h, title, condition
    (10, 108, "Steps 1–3", "Start date, about you, home address · everyone"),
    (128, 104, "Step 4", "Family · everyone"),
    (242, 238, "Step 5", "Citizenship and permit · only if living in Switzerland"),
    (490, 196, "Step 6", "Source tax · only if liable"),
    (696, 88, "Step 7", "Summary and confirmation · everyone"),
    (794, 120, "Hand-over", "what each receiver gets"),
]
DX = [230, 380, 530, 680, 830, 980, 1128]  # diamond centres in step 5
DCY = 366


def fig_person():
    b = []
    for i, (y, h, t, c) in enumerate(LANES):
        b.append(f'<rect class="lane{i % 2}" x="0" y="{y}" width="1200" height="{h}" rx="6"/>')
        b.append(f'<text x="14" y="{y + 24}" font-size="14" font-weight="700">{esc(t)}</text>')
        b.append(tlines(wrap(c, 150, 11), 14, y + 42, 11, 14, "sub lanesub", anchor="start"))
    # lane 1
    y = 40
    b.append(box(170, y, 140, 52, "First working day", None, "q", "first_working_day"))
    b.append(box(330, y, 150, 52, "Insurance start", "computed", "dv", "insurance_start_date"))
    b.append(arrow([(310, y + 26), (330, y + 26)], eid="e_ins", cls="e dash"))
    b.append(box(500, y, 140, 52, "Name, date of birth", None, "q", "person"))
    b.append(box(660, y, 160, 52, "Street, number, postcode, town", None, "q", "address"))
    b.append(box(840, y, 120, 52, "Country", None, "q", "address_country"))
    b.append(box(1010, y, 170, 52, "Canton", None, "q", "canton"))
    b.append(arrow([(960, y + 26), (1010, y + 26)], "if Switzerland", 985, y + 18, "e_canton"))
    # lane 2
    y = 156
    b.append(box(170, y, 140, 50, "Civil status", None, "q", "civil_status"))
    b.append(diamond(430, y + 25, 190, 62, "Married or registered partnership?", "d", "d_married1"))
    b.append(arrow([(310, y + 25), (335, y + 25)], eid="e_civ"))
    b.append(box(580, y, 170, 50, "Spouse’s date of birth", None, "q", "spouse_date_of_birth"))
    b.append(arrow([(525, y + 25), (580, y + 25)], "yes", eid="e_sdob"))
    b.append(box(800, y - 4, 380, 58, "Computed: civil status in the fund’s words and in the calculator’s words",
                 "pension_civil_status, tax_civil_status", "dv", "civil_derived", 12))
    # lane 3: who pays source tax
    b.append(f'<g class="bar nl" id="b_nl" data-n="b_nl"><rect x="320" y="256" width="870" height="30" rx="6"/>'
             f'<text x="335" y="276" font-size="13" font-weight="700">NOT LIABLE for source tax → step 6 skipped</text>'
             f'<text x="1178" y="276" font-size="12" text-anchor="end" class="reason" id="t_nl"></text></g>')
    b.append(f'<g class="bar li" id="b_li" data-n="b_li"><rect x="170" y="440" width="1020" height="30" rx="6"/>'
             f'<text x="185" y="460" font-size="13" font-weight="700">LIABLE for source tax → step 6</text>'
             f'<text x="1178" y="460" font-size="12" text-anchor="end" class="reason" id="t_li"></text></g>')
    labels = [("d_live", "Lives in Switzerland?", "dd"), ("is_swiss", "Swiss citizen?", "d"), ("has_c_permit", "C permit?", "d"),
              ("d_married2", "Married or partnered?", "dd"), ("spouse_lives_in_switzerland", "Spouse lives in Switzerland?", "d"),
              ("spouse_is_swiss", "Spouse Swiss?", "d"), ("spouse_has_c_permit", "Spouse has a C permit?", "d")]
    for (nid, t, cls), cx in zip(labels, DX):
        b.append(diamond(cx, DCY, 132, 76, t, cls, nid))
    cont = ["yes", "no", "no", "yes", "yes", "no"]
    for i, lab in enumerate(cont):
        b.append(arrow([(DX[i] + 66, DCY), (DX[i + 1] - 66, DCY)], lab, eid=f"c{i}"))
    ups = {1: "yes", 2: "yes", 5: "yes", 6: "yes"}
    downs = {0: "no", 3: "no", 4: "no", 6: "no"}
    for i, lab in ups.items():
        b.append(arrow([(DX[i], DCY - 38), (DX[i], 286)], lab, DX[i] + 5, 312, f"u{i}", anchor="start"))
    for i, lab in downs.items():
        b.append(arrow([(DX[i], DCY + 38), (DX[i], 440)], lab, DX[i] + 5, 424, f"d{i}", anchor="start"))
    b.append(arrow([(240, 232), (230, DCY - 38)], eid="e_in5"))
    # lane 4: source tax
    b.append(arrow([(230, 470), (230, 512)], eid="e_li"))
    y = 512
    b.append(box(170, y, 130, 50, "Church member?", None, "q", "church_member"))
    b.append(box(312, y, 150, 50, "Spouse has income?", "if married / partnered", "q", "spouse_has_income"))
    b.append(box(474, y, 190, 50, "Children", "per child 2–9 questions, depending on the answers", "q", "children"))
    b.append(diamond(760, y + 25, 150, 62, "Where does the person live?", "dd", "d_where"))
    b.append(box(665, 600, 190, 40, "Switzerland or other country: nothing more", None, "note", "where_none", 11))
    b.append(arrow([(760, y + 56), (760, 600)], eid="e_none"))
    rx1, rx2 = 875, 1040
    b.append(box(rx1, 506, 150, 38, "Germany: return home daily?", None, "q", "daily_return_germany", 11.5))
    b.append(box(rx2, 506, 150, 38, "Residence certificate provided?", None, "q", "residence_certificate_provided", 11.5))
    b.append(box(rx1, 556, 150, 38, "Daily return reasonable?", None, "q", "daily_return_reasonable", 11.5))
    b.append(box(rx2, 556, 150, 38, "Proof of > 60 non-return days?", None, "q", "proof_non_return_days_over_60", 11.5))
    b.append(box(rx1, 626, 150, 38, "Liechtenstein: return home daily?", None, "q", "daily_return_liechtenstein", 11.5))
    b.append(box(rx2, 626, 150, 38, "More than 45 non-return days?", None, "q", "non_return_days_over_45", 11.5))
    b.append(arrow([(835, y + 25), (855, y + 25), (855, 525), (rx1, 525)], "DE", 850, 518, "e_de", anchor="end"))
    b.append(arrow([(835, y + 25), (855, y + 25), (855, 645), (rx1, 645)], "LI", 850, 640, "e_lix", anchor="end"))
    b.append(arrow([(rx1 + 150, 525), (rx2, 525)], "yes", eid="e_de_y"))
    b.append(arrow([(rx1 + 75, 544), (rx1 + 75, 556)], None, eid="e_de_n"))
    b.append(f'<text x="{rx1 + 80}" y="553" font-size="10" class="lab">no</text>')
    b.append(arrow([(rx1 + 150, 575), (rx2, 575)], "yes", eid="e_de_r"))
    b.append(arrow([(rx1 + 150, 645), (rx2, 645)], "no", eid="e_li_n"))
    # lane 5: finish
    y = 716
    b.append(arrow([(320, 271), (160, 271), (160, y + 24), (170, y + 24)], eid="e_nl_fin", cls="e"))
    b.append(arrow([(400, 590), (400, y)], eid="e_st_fin"))
    b.append(box(170, y, 330, 48, "Notice: bring your residence permit", "only if not Swiss or living abroad", "nt", "bring_permit_reminder"))
    b.append(box(540, y, 200, 48, "Summary and confirm", None, "q", "confirm"))
    b.append(f'<text x="770" y="{y + 22}" font-size="11.5" class="sub">Answers can be changed until the day before the start;</text>'
             f'<text x="770" y="{y + 37}" font-size="11.5" class="sub">a change re-computes and tells HR what to update (D-21).</text>')
    # lane 6: outputs
    y = 822
    b.append(arrow([(640, 764), (330, y)], eid="o_pf"))
    b.append(arrow([(640, 764), (660, y)], eid="o_zh"))
    b.append(arrow([(640, 764), (1010, y)], eid="o_hr"))
    b.append(box(170, y, 320, 80, "Pension fund portal", "name, date of birth, canton, insurance start, civil status, spouse’s date of birth", "out", "pension_fund"))
    b.append(f'<g class="out" id="zh_source_tax" data-n="zh_source_tax"><rect x="510" y="{y}" width="300" height="80" rx="7"/>'
             f'<text x="660" y="{y + 22}" text-anchor="middle" font-size="12.5" font-weight="600">Zurich source-tax calculator</text>'
             f'<text x="660" y="{y + 38}" text-anchor="middle" font-size="11" class="sub">only if liable; HR enters the answers</text>'
             f'<text x="660" y="{y + 64}" text-anchor="middle" font-size="16" font-weight="700" id="t_zh"></text></g>')
    b.append(box(830, y, 360, 80, "HR record and tasks", "address, start date, liable + reason, follow-up tasks (canton abroad, partnership, missing documents)", "out", "hr_employer"))
    return svg(1200, 916, "".join(b), "How one person goes through the onboarding form: seven steps, the source-tax decision, and the three hand-overs")


# ------------------------------------------------------------------ persona routes, computed
def route(p):
    res = S.fill(p.get("answers") or {})
    v, asked = res["values"], res["asked"]
    married = v["civil_status"] in ("married", "registered_partnership")
    lit, edges = set(), set()
    always = ["first_working_day", "insurance_start_date", "person", "address", "address_country", "civil_status",
              "d_married1", "civil_derived", "d_live", "confirm", "pension_fund", "hr_employer"]
    lit |= set(always)
    edges |= {"e_ins", "e_civ", "e_in5", "o_pf", "o_hr"}
    for q in ("canton", "spouse_date_of_birth", "is_swiss", "has_c_permit", "spouse_lives_in_switzerland",
              "spouse_is_swiss", "spouse_has_c_permit", "church_member", "spouse_has_income", "children",
              "daily_return_germany", "residence_certificate_provided", "daily_return_reasonable",
              "proof_non_return_days_over_60", "daily_return_liechtenstein", "non_return_days_over_45",
              "bring_permit_reminder"):
        if q in asked:
            lit.add(q)
    if "canton" in asked: edges.add("e_canton")
    if "spouse_date_of_birth" in asked: edges.add("e_sdob")
    live = v["lives_in_switzerland"]
    if live is False:
        edges.add("d0")
    elif live:
        edges.add("c0")
        if v["is_swiss"]: edges.add("u1")
        elif v["is_swiss"] is False:
            edges.add("c1")
            if v["has_c_permit"]: edges.add("u2")
            elif v["has_c_permit"] is False:
                edges.add("c2"); lit.add("d_married2")
                if not married: edges.add("d3")
                else:
                    edges.add("c3")
                    if v["spouse_lives_in_switzerland"] is False: edges.add("d4")
                    elif v["spouse_lives_in_switzerland"]:
                        edges.add("c4")
                        if v["spouse_is_swiss"]: edges.add("u5")
                        elif v["spouse_is_swiss"] is False:
                            edges.add("c5")
                            edges.add("u6" if v["spouse_has_c_permit"] else "d6")
    liable = v["source_tax_liable"]
    if liable:
        lit |= {"b_li", "d_where", "zh_source_tax"}
        edges |= {"e_li", "e_st_fin", "o_zh"}
        g = v["residence_country_group"]
        if g == "DE":
            edges.add("e_de")
            if v.get("daily_return_germany"): edges.add("e_de_y")
            elif v.get("daily_return_germany") is False:
                edges.add("e_de_n")
                if v.get("daily_return_reasonable"): edges.add("e_de_r")
        elif g == "LI":
            edges.add("e_lix")
            if v.get("daily_return_liechtenstein") is False: edges.add("e_li_n")
        else:
            lit.add("where_none"); edges.add("e_none")
    elif liable is False:
        lit.add("b_nl"); edges.add("e_nl_fin")
    # outcome card, from the real payloads
    _, hr, _ = RC.payload(S.outputs["hr_employer"], res)
    _, pf, _ = RC.payload(S.outputs["pension_fund"], res)
    calc = None
    if liable:
        ok, ca, _ = RC.calc_answers_for(res)
        calc, _ = RC.replay(ca)
    n_q = len([q for q in asked if S.items[q]["kind"] == "question"])
    n_child = sum(len([q for q in e["asked"] if S.items[q]["kind"] == "question"]) for e in res["entries"].get("children", []))
    tasks = [str(val) for t, val in hr.items() if t.startswith("HR:task_") and val]
    asked_labels = [S.items[q]["label"] for q in S.ordered([q for q in asked if S.items[q]["kind"] == "question"])]
    asked_ids = set(asked) | {q for e in res["entries"].get("children", []) for q in e["asked"]}
    return {
        "asked_ids": sorted(asked_ids),
        "id": p["id"], "desc": p.get("description", ""), "lit": sorted(lit), "edges": sorted(edges),
        "liable": liable, "reason": hr.get("HR:source_tax_reason"), "calc": calc,
        "ins": pf.get("S2:P-01.insurance_start_date"), "pf_civil": pf.get("S2:P-01.civil_status"),
        "n_q": n_q, "n_child": n_child, "tasks": tasks, "asked": asked_labels,
        "sources": p.get("sources", []), "assumed": p.get("assumed", []),
        "first": (p.get("answers") or {}).get("first_name") or "",
    }


scen = yaml.safe_load((S.dir / "scenarios.yaml").read_text())
scen = scen.get("scenarios", scen) if isinstance(scen, dict) else scen
ROUTES = [route(p) for p in scen]


# ------------------------------------------------------------------ figure 4: persons as tests
def fig_checks():
    b = [box(20, 30, 250, 92, "27 test persons", "scenarios.yaml: 10 from the sources (Julia, Maria, Tomás, Stefan …) and 17 edge cases, each with its expected outcome", "src"),
         box(20, 152, 250, 80, "3,000 random persons", "fuzz: random answers to every question that is shown", "src"),
         box(330, 66, 240, 130, "Form simulation", "spec.py runs the conditions written in requirements/: which questions are shown, which are required, what is computed. The prototype runs the same logic in the browser.", "dv")]
    b += [arrow([(270, 76), (330, 110)], "answers"), arrow([(270, 192), (330, 160)], "answers")]
    checks = [("Expected values, asked / not asked", "every test person: is the result what the sources say?", "27 / 27"),
              ("Hand-overs complete", "no required field empty for the fund, the calculator or HR; insurance start is a 1st", "0 problems"),
              ("Calculator replay", "our answers are clicked through the crawled Zurich calculator; it must reach a result", "every liable person")]
    for i, (t, s, r) in enumerate(checks):
        yy = 16 + i * 84
        b.append(box(630, yy, 330, 70, t, s, "gate"))
        b.append(arrow([(570, 131), (630, yy + 35)]))
        b.append(box(990, yy + 12, 190, 46, "✓ " + r, None, "ok"))
        b.append(arrow([(960, yy + 35), (990, yy + 35)]))
    b.append(box(330, 270, 850, 50, "Testing the tests: 10 typical mistakes are injected into a copy of the requirements (wrong start-date rule, a tax question asked of Maria, a fake citation …); each must turn a check red → 10 / 10 caught",
                 None, "note", None, 12))
    return svg(1200, 330, "".join(b), "The test persons and 3,000 random persons run through the form simulation; three checks compare the outcome")


# ------------------------------------------------------------------ figure 5: a source changes
def fig_change():
    steps = [("Detect", "re-crawl / new file; snapshot.meta differs"), ("Localise", "which units changed → which claims and requirement files cite them"),
             ("Rerun", "only the affected stages: extract → reconcile → generate"), ("Decide", "if it changes what we ask, the human decides"),
             ("Re-prove", "the same gates run again: lint, test persons, replay, fuzz"), ("Hand over", "git diff requirements/ = the change for engineering")]
    b = []
    for i, (t, s) in enumerate(steps):
        x = 20 + i * 197
        b.append(box(x, 20, 170, 86, t, s, "human" if t == "Decide" else ("ai" if t == "Rerun" else "q")))
        if i:
            b.append(arrow([(x - 27, 63), (x, 63)]))
    return svg(1200, 120, "".join(b), "When a source changes: detect, localise, rerun the affected stages, decide, re-prove, hand over the diff")



# ------------------------------------------------------------------ figure: question map (every question, when, who needs it)
from expr import names as expr_names

# short label, when it is asked (plain words), category. Checked below: every question and notice must be here,
# and the plain words must name every item the real condition reads (so they cannot silently drift).
PLAIN = {
    "first_working_day": ("First working day", "everyone", "all"),
    "first_name": ("First name", "everyone", "all"),
    "last_name": ("Last name", "everyone", "all"),
    "date_of_birth": ("Date of birth", "everyone", "all"),
    "address_street": ("Street", "everyone", "all"),
    "address_house_number": ("House number", "everyone", "all"),
    "address_postcode": ("Postcode", "everyone", "all"),
    "address_town": ("Town", "everyone", "all"),
    "address_country": ("Country", "everyone", "all"),
    "canton": ("Canton", "lives in Switzerland", "ch"),
    "civil_status": ("Civil status", "everyone", "all"),
    "spouse_date_of_birth": ("Spouse’s date of birth", "married or registered partnership", "fam"),
    "is_swiss": ("Swiss citizen?", "lives in Switzerland", "ch"),
    "has_c_permit": ("C permit?", "lives in CH, not Swiss", "ch"),
    "spouse_lives_in_switzerland": ("Spouse lives in Switzerland?", "lives in CH, not Swiss, no C, married", "ch"),
    "spouse_is_swiss": ("Spouse Swiss?", "spouse lives in Switzerland", "ch"),
    "spouse_has_c_permit": ("Spouse has a C permit?", "spouse in CH, not Swiss", "ch"),
    "church_member": ("Member of a recognised church?", "liable", "tax"),
    "spouse_has_income": ("Spouse has income?", "liable, married or partnered", "tax"),
    "children": ("Children (a list)", "liable", "tax"),
    "child_group": ("Minor, or adult in first education?", "every child", "kid"),
    "child_in_same_household": ("Lives in your household?", "every child", "kid"),
    "child_custody_type": ("Shared or sole custody?", "minor, in household", "kid"),
    "child_has_custody": ("Do you have custody?", "minor, elsewhere, not married", "kid"),
    "child_shared_custody": ("Do you share custody?", "minor, elsewhere, married", "kid"),
    "child_common_household_other_parent": ("Live with the other parent?", "in household: adult or shared custody", "kid"),
    "child_alternating_care": ("Alternating care?", "minor with custody, parents apart", "kid"),
    "child_main_financial_contributor": ("Who pays more?", "alternating care, or with other parent", "kid"),
    "child_mainly_supported": ("You pay more than half?", "adult, not with both parents", "kid"),
    "daily_return_germany": ("Germany: return home daily?", "liable, lives in Germany", "tax"),
    "residence_certificate_provided": ("Certificate of residence provided?", "… returns daily", "tax"),
    "daily_return_reasonable": ("Daily return reasonable (< 100 km)?", "… does not return daily", "tax"),
    "proof_non_return_days_over_60": ("Proof of > 60 days away provided?", "… return reasonable", "tax"),
    "daily_return_liechtenstein": ("Liechtenstein: return home daily?", "liable, lives in Liechtenstein", "tax"),
    "non_return_days_over_45": ("More than 45 days away?", "… does not return daily", "tax"),
    "bring_permit_reminder": ("Notice: bring your permit", "not Swiss, or lives abroad", "ch"),
}
DERIVED_PLAIN = {
    "insurance_start_date": "Insurance start (a 1st)",
    "lives_in_switzerland": "Lives in Switzerland",
    "residence_country_group": "Country group",
    "source_tax_liable": "Liable for source tax",
    "pension_civil_status": "Civil status for the fund",
    "tax_civil_status": "Civil status for the tax",
    "has_children": "Has children",
    "tax_income_type": "Income type (fixed)",
}
RECV = {"pension_fund": "Pension fund", "zh_source_tax": "Zurich calculator", "hr_employer": "HR record + tasks"}
CAT_TXT = {"all": "everyone", "ch": "only some residents", "fam": "only married / partnered", "tax": "only if liable", "kid": "per child"}

_missing = [i for i, f in S.items.items() if f["kind"] in ("question", "notice") and i not in PLAIN]
assert not _missing, f"build_flow PLAIN has no entry for {_missing}"
assert not [i for i, f in S.items.items() if f["kind"] == "derived" and i not in DERIVED_PLAIN]


def qmap():
    order = S.ordered([i for i, f in S.items.items() if f["kind"] in ("question", "notice")])
    steps = S.process.get("steps", [])
    rows, y = [], 16
    ROW, HEAD = 27, 34
    ypos = {}
    for st in steps:
        its = [i for i in order if S.items[i].get("step") == st["id"]]
        if not its:
            continue
        cond = st.get("show_when", "true")
        ctext = {"true": "everyone", "lives_in_switzerland": "only if living in Switzerland",
                 "source_tax_liable": "only if liable for source tax"}.get(str(cond), str(cond))
        rows.append(f'<text x="20" y="{y + 21}" font-size="15" font-weight="700">{esc(st.get("title", st["id"]))}</text>'
                    f'<text x="560" y="{y + 21}" font-size="12" text-anchor="end" class="sub">step shown to: {esc(ctext)}</text>')
        y += HEAD
        for i in its:
            lab, when, cat = PLAIN[i]
            ind = 16 if S.items[i].get("parent_list") else 0
            ypos[i] = y + ROW / 2
            rows.append(f'<g class="qr c-{cat}" data-q="{i}" tabindex="0"><rect x="16" y="{y}" width="548" height="{ROW - 2}" rx="4" class="rowbg"/>'
                        f'<rect x="16" y="{y}" width="4" height="{ROW - 2}" class="tick"/>'
                        f'<text x="{28 + ind}" y="{y + 18}" font-size="14" font-weight="600">{"↳ " if ind else ""}{esc(lab)}</text>'
                        f'<text x="556" y="{y + 18}" font-size="12.5" text-anchor="end" class="when">{esc(when)}</text></g>')
            y += ROW
        y += 8
    H = y + 10
    # computed values: placed near the mean of their inputs
    dv = [i for i, f in S.items.items() if f["kind"] == "derived"]
    inputs = {d: [q for q in order if d in (S.items[q].get("used_by") or [])] for d in dv}
    want = {d: (sum(ypos[q] for q in inputs[d]) / len(inputs[d]) if inputs[d] else H - 60) for d in dv}
    placed, cy = {}, 0
    for d in sorted(dv, key=lambda d: want[d]):
        cy = max(want[d], cy + 52)
        placed[d] = cy
    dvx, dvw, rx, rw = 618, 196, 868, 166
    body = rows[:]
    lines = []

    def curve(x1, y1, x2, y2, a, b, cls="ln"):
        m = (x1 + x2) / 2
        lines.append(f'<path class="{cls}" data-a="{a}" data-b="{b}" d="M{x1},{y1} C{m},{y1} {m},{y2} {x2},{y2}"/>')

    # receivers: three boxes spread over the height
    rh = (H - 40) / 3
    rpos = {}
    for k, (o, lab) in enumerate(RECV.items()):
        top = 16 + k * (rh + 4)
        rpos[o] = (top, rh - 4)
        n = len(S.outputs[o].get("mappings") or [])
        aw = S.outputs[o].get("applies_when", "true")
        body.append(f'<g class="rv" data-r="{o}" tabindex="0"><rect x="{rx}" y="{top}" width="{rw}" height="{rh - 4}" rx="8"/>'
                    f'<text x="{rx + rw / 2}" y="{top + rh / 2 - 8}" text-anchor="middle" font-size="16" font-weight="700">{esc(lab)}</text>'
                    f'<text x="{rx + rw / 2}" y="{top + rh / 2 + 12}" text-anchor="middle" font-size="13" class="sub">{n} fields</text>'
                    f'<text x="{rx + rw / 2}" y="{top + rh / 2 + 30}" text-anchor="middle" font-size="13" class="sub">{"everyone" if str(aw).lower() == "true" else "only if liable"}</text></g>')

    def rend(o, y):
        top, h = rpos[o]
        return top + 12 + (y / H) * (h - 24)

    for d, yy in placed.items():
        body.append(f'<g class="cv" data-c="{d}" tabindex="0"><rect x="{dvx}" y="{yy - 18}" width="{dvw}" height="36" rx="18"/>'
                    f'<text x="{dvx + dvw / 2}" y="{yy + 5}" text-anchor="middle" font-size="13" font-weight="600">{esc(DERIVED_PLAIN[d])}</text></g>')
    for q in order:
        ub = S.items[q].get("used_by") or []
        for t in ub:
            if t in placed:
                curve(566, ypos[q], dvx, placed[t], q, t)
            elif t in RECV:
                curve(566, ypos[q], rx, rend(t, ypos[q]), q, t)
    for d in dv:
        for t in S.items[d].get("used_by") or []:
            if t in RECV:
                curve(dvx + dvw, placed[d], rx, rend(t, placed[d]), d, t)
    hd = (f'<text x="20" y="10" font-size="12" class="sub" font-weight="700">QUESTIONS, IN ORDER · ASKED WHEN →</text>'
          f'<text x="{dvx + dvw / 2}" y="10" font-size="12" class="sub" text-anchor="middle" font-weight="700">COMPUTED, NEVER ASKED</text>'
          f'<text x="{rx + rw / 2}" y="10" font-size="12" class="sub" text-anchor="middle" font-weight="700">WHO NEEDS IT</text>')
    return svg(1040, H, hd + '<g class="lines">' + "".join(lines) + "</g>" + "".join(body),
               "Every question in the order it is asked, when it is asked, and lines to the computed values and receivers that use it")


def _plain_expr(src):
    return "everyone" if str(src).strip().lower() == "true" else str(src)


def info():
    out = {}
    q_ids = [i for i, f in S.items.items() if f["kind"] in ("question", "notice")]
    for i, f in S.items.items():
        reads = sorted(expr_names(str(f.get("compute") if f["kind"] == "derived" else f.get("ask_when", "true"))))
        decides = [PLAIN[q][0] for q in S.ordered(q_ids) if i in expr_names(str(S.items[q].get("ask_when", "true")))]
        ub = f.get("used_by") or []
        out[i] = {
            "title": PLAIN[i][0] if i in PLAIN else DERIVED_PLAIN[i],
            "full": f.get("label") or "",
            "kind": {"question": "Question", "notice": "Notice (no answer)", "derived": "Computed, never asked"}[f["kind"]],
            "when": PLAIN[i][1] if i in PLAIN else None,
            "expr": str(f.get("ask_when", "true")) if f["kind"] != "derived" else None,
            "req": str(f.get("required_when", "true")) if f["kind"] == "question" else None,
            "compute": str(f.get("compute")) if f["kind"] == "derived" else None,
            "reads": [PLAIN.get(r, (DERIVED_PLAIN.get(r, r),))[0] for r in reads],
            "decides": decides,
            "feeds": [DERIVED_PLAIN[t] for t in ub if t in DERIVED_PLAIN],
            "needs": [RECV[t] for t in ub if t in RECV],
            "evidence": (f.get("sources") or []) + (f.get("decisions") or []) + (f.get("open_questions") or []),
            "file": S.paths[i].relative_to(ROOT).as_posix(),
            "type": f.get("type"),
            "options": [o.get("label") for o in (f.get("options") or [])],
        }
    for o, lab in RECV.items():
        ins = [PLAIN[q][0] for q in S.ordered(q_ids) if o in (S.items[q].get("used_by") or [])]
        ins += [DERIVED_PLAIN[d] for d, f in S.items.items() if f["kind"] == "derived" and o in (f.get("used_by") or [])]
        out[o] = {"title": lab, "kind": "Receiver", "fields": [m["target"] for m in S.outputs[o].get("mappings") or []],
                  "inputs": ins, "applies": str(S.outputs[o].get("applies_when", "true")),
                  "file": S.paths["output:" + o].relative_to(ROOT).as_posix()}
    return out


DECISIONS = [
    ("Ask facts, compute conclusions", "We ask “Swiss? C permit? spouse lives here?” and compute liability. The employee never has to know the tax rule, and the rule lives in one place.", "D-04–D-06, D-11"),
    ("Ask once, translate per receiver", "One civil-status question feeds the fund (its 4 values) and the calculator (its 2 groups). One address gives residence, country group and HR’s record.", "D-07, D-08"),
    ("Only ask whom it concerns", "Tax questions only for people liable for source tax; Swiss residents see none of them. Church: one yes/no, never which church.", "D-03, D-13"),
    ("Order follows dependencies", "Start date first (HR’s first concern); family before citizenship, because the spouse exception needs civil status.", "D-17"),
    ("Living abroad = always liable", "The HR meeting says so; the calculator still decides the tariff (and for Liechtenstein, whether tax applies at all).", "D-01, D-02"),
    ("Insurance start is computed", "1st of the month, or the next 1st: fixes Julia’s case (moved to the 15th, insurance on 1 April) by rule, not by HR memory.", "D-11"),
    ("Hand over answers, not the tariff", "HR enters our answers in the official calculator; we do not re-implement a legal calculation. The crawl proves the answers are always enough.", "D-16"),
    ("Where the sources are silent, HR gets a task", "Registered partnership, separated, canton for people abroad: no guessing, a visible task and an open question instead.", "D-08, D-15, OQ-01–04"),
    ("Editable until day 1, changes become tasks", "A changed start date re-computes the insurance start and tells HR exactly what to update.", "D-21"),
]

PIPE_DECISIONS = [
    ("Crawl the calculator instead of reading it", "Its logic is observed in all 1,912 states, not guessed by a model; every tariff we cite comes from the real site."),
    ("Every AI step is followed by a code check", "Quotes must be verbatim, every source unit covered, every claim mapped. AI does judgement, code catches invention and omission."),
    ("Every line cites its source", "Claims and requirements carry ids (S3:T-44, S2:P-05, S1:leaf:244). When a source changes, the affected requirements are found by search."),
    ("Agents propose, people decide", "22 product calls were made by a person. What is still open has an interim behaviour, so building is never blocked."),
    ("Requirements you can execute", "Conditions are written in a small expression language, so the same files drive lint, 27 test persons, 3,000 random persons, the calculator replay and the prototype."),
    ("Test the tests", "10 injected mistakes must each turn a check red (10/10), and three independent reviewer agents re-read the sources."),
]


def decision_tables():
    a = "".join(f"<tr><td><b>{esc(t)}</b></td><td>{esc(w)}</td><td class='mono'>{esc(r)}</td></tr>" for t, w, r in DECISIONS)
    b = "".join(f"<tr><td><b>{esc(t)}</b></td><td>{esc(w)}</td></tr>" for t, w in PIPE_DECISIONS)
    return (f"<h3>The product: what we ask, and why</h3><div class='tw'><table><thead><tr><th>Decision</th><th>Why</th><th>Ref</th></tr></thead><tbody>{a}</tbody></table></div>"
            f"<h3>The pipeline: how we make sure it is right</h3><div class='tw'><table><thead><tr><th>Decision</th><th>Why</th></tr></thead><tbody>{b}</tbody></table></div>")


INFO = info()

# ------------------------------------------------------------------ page
CSS = r"""
/* VOICE work: an explainer a reviewer reads once and then uses to follow a person through
   IDEA a wiring diagram: the pipeline as a production line, the form as a switchboard a person lights up
   PICTURE the person diagram with one route glowing green while everything else goes grey
   COLOUR warm paper; three role hues (code blue, AI violet, human orange); green only for the lit route
   TYPE system sans; numbers and ids in mono
   LAYOUT laptop: header, wide figures, tables; phone: same order, figures scroll sideways */
:root{color-scheme:light dark;--bg:light-dark(#f3f0ea,#151412);--panel:light-dark(#fff,#201e1b);--ink:light-dark(#171512,#ece8e1);
--mute:light-dark(#625c54,#a39b90);--line:light-dark(#cfc8bd,#433d36);--lane0:light-dark(#ebe6dd,#1c1a18);--lane1:light-dark(#f7f4ee,#24211e);
--code:light-dark(#2459a8,#86b2ff);--ai:light-dark(#7840b5,#c7a2ff);--human:light-dark(#b9481d,#ff9c6e);--lit:light-dark(#0b7a5a,#52d6a8);
--litbg:light-dark(#dff4ec,#123a2e);--nl:light-dark(#e3eefb,#16283f);--li:light-dark(#fbe6dc,#3d2015)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-x:clip}
header,section{max-width:1240px;margin:0 auto;padding:28px max(3vw,16px) 8px}
h1{font-size:clamp(30px,4.4vw,46px);line-height:1.05;letter-spacing:-.02em;margin:8px 0 10px;text-wrap:balance}
h2{font-size:clamp(22px,2.6vw,28px);letter-spacing:-.01em;margin:26px 0 6px;text-wrap:balance}
p{max-width:78ch;margin:6px 0 10px}.lede{font-size:18px;color:var(--mute)}
code,.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.88em}
figure{margin:12px 0 8px}.fig{overflow-x:auto;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px}
.fig svg{display:block;width:100%;min-width:900px;height:auto;color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
figcaption{font-size:14px;color:var(--mute);margin-top:8px;max-width:90ch}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;margin:6px 0}.legend span{display:flex;align-items:center;gap:7px}
.sw{width:14px;height:14px;border-radius:4px;border:2px solid}
svg text{fill:currentColor}svg .sub{fill:var(--mute)}svg .lab{fill:var(--mute);font-style:italic}
svg rect,svg polygon{stroke-width:1.5}
.stage rect{fill:var(--panel);stroke:var(--line)}.stage .chip{stroke:none}
.stage.code>rect:first-child{stroke:var(--code);stroke-width:2.5}.stage.code .chip{fill:var(--code)}
.stage.ai>rect:first-child{stroke:var(--ai);stroke-width:2.5}.stage.ai .chip{fill:var(--ai)}
.stage.human>rect:first-child{stroke:var(--human);stroke-width:2.5}.stage.human .chip{fill:var(--human)}
.stage.both>rect:first-child{stroke:var(--code);stroke-width:2.5;stroke-dasharray:10 5}.stage.both .chip{fill:var(--ai)}
svg .chipt{fill:var(--panel)}
.src rect{fill:var(--lane0);stroke:var(--line)}.art rect{fill:var(--lane1);stroke:var(--ink)}
.gate rect{fill:var(--panel);stroke:var(--ink);stroke-dasharray:4 3}.gl{stroke:var(--ink);stroke-dasharray:3 3}
.q rect{fill:var(--panel);stroke:var(--ink)}.dv rect{fill:var(--panel);stroke:var(--mute);stroke-dasharray:5 4}
.nt rect{fill:var(--panel);stroke:var(--ink);stroke-width:1.5}.note rect{fill:transparent;stroke:var(--line)}
.ok rect{fill:var(--litbg);stroke:var(--lit)}.ok text{fill:var(--lit)}
.out rect{fill:var(--panel);stroke:var(--ink);stroke-width:2}
.human rect{fill:var(--panel);stroke:var(--human);stroke-width:2.5}.ai rect{fill:var(--panel);stroke:var(--ai);stroke-width:2.5}
.d polygon{fill:var(--panel);stroke:var(--ink)}.dd polygon{fill:var(--panel);stroke:var(--mute);stroke-dasharray:5 4}
.bar.nl rect{fill:var(--nl);stroke:var(--code)}.bar.li rect{fill:var(--li);stroke:var(--human)}
.lane0{fill:var(--lane0)}.lane1{fill:var(--lane1)}
.e polyline{stroke:var(--ink);stroke-width:1.4}.e.dash polyline{stroke-dasharray:4 3}.e.back polyline{stroke:var(--human);stroke-width:1.6}
.e.back text{fill:var(--human)}
/* person routes */
#person.on [data-n]{opacity:.22;transition:opacity .2s}#person.on [data-e]{opacity:.15;transition:opacity .2s}
#person.on .lit{opacity:1}#person.on .lit rect,#person.on .lit polygon{stroke:var(--lit);stroke-width:2.6}
#person.on [data-n].lit rect,#person.on [data-n].lit polygon{fill:var(--litbg)}
#person.on .lit polyline{stroke:var(--lit);stroke-width:2.6}#person.on .lit text.lab{fill:var(--lit);font-weight:700}
#person .reason{font-style:italic}
.pick{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.pick button{font:inherit;font-size:14px;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:999px;padding:6px 13px;min-height:36px;cursor:pointer}
.pick button[aria-pressed=true]{background:var(--lit);border-color:var(--lit);color:var(--panel);font-weight:600}
.pick select{font:inherit;font-size:14px;min-height:36px;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:8px;padding:4px 8px;max-width:100%}
button:focus-visible,select:focus-visible{outline:3px solid var(--lit);outline-offset:2px}
.card{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:10px;margin:10px 0}
.kv{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px 12px}
.kv .k{font-size:12px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}.kv .v{font-size:20px;font-weight:700;line-height:1.2}
.kv .v.small{font-size:15px;font-weight:500}
.desc{font-weight:600;font-size:17px;margin:6px 0 0}.srcs{font-size:13px;color:var(--mute)}
details{margin:6px 0 0}summary{cursor:pointer;color:var(--mute);font-size:14px}details ol{margin:6px 0;columns:2 300px;font-size:14px}
table{border-collapse:collapse;width:100%;font-size:14px;background:var(--panel);border:1px solid var(--line);border-radius:8px}
th,td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.tw{overflow-x:auto}.tw table{min-width:820px}
.who{display:inline-block;white-space:nowrap;border-radius:999px;padding:1px 9px;font-size:12px;font-weight:600;color:var(--panel)}
.who.code{background:var(--code)}.who.ai{background:var(--ai)}.who.human{background:var(--human)}.who.both{background:linear-gradient(90deg,var(--code),var(--ai))}
h3{font-size:18px;margin:22px 0 8px}
.qgrid{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:16px;align-items:start}
.qgrid .fig svg{min-width:760px}
#qinfo{position:sticky;top:12px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px 16px;font-size:14px;max-height:calc(100vh - 24px);overflow:auto}
#qinfo h4{margin:0 0 2px;font-size:17px}#qinfo .kind{font-size:12px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
#qinfo dl{margin:8px 0 0;display:grid;gap:2px}#qinfo dt{font-weight:700;margin-top:8px;font-size:13px}#qinfo dd{margin:0}
#qinfo .tagl span{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:0 8px;margin:2px 3px 0 0;font-size:12.5px}
@media(max-width:980px){.qgrid{grid-template-columns:minmax(0,1fr)}#qinfo{position:static;max-height:none}}
#qmap .rowbg{fill:transparent}#qmap .qr:hover .rowbg,#qmap .qr.sel .rowbg{fill:var(--litbg)}
#qmap .tick{fill:var(--mute)}#qmap .c-ch .tick{fill:var(--code)}#qmap .c-tax .tick{fill:var(--human)}#qmap .c-kid .tick{fill:var(--ai)}#qmap .c-fam .tick{fill:var(--ink)}
#qmap .when{fill:var(--mute)}#qmap .c-ch .when{fill:var(--code)}#qmap .c-tax .when{fill:var(--human)}#qmap .c-kid .when{fill:var(--ai)}
#qmap .qr,#qmap .cv,#qmap .rv{cursor:pointer;outline:none}
#qmap .cv rect{fill:var(--panel);stroke:var(--mute);stroke-dasharray:5 4}#qmap .rv rect{fill:var(--panel);stroke:var(--ink);stroke-width:2}
#qmap .ln{fill:none;stroke:var(--mute);stroke-width:1;opacity:.28}
#qmap .ln.hl{stroke:var(--lit);stroke-width:2.2;opacity:1}
#qmap .cv.hl rect,#qmap .rv.hl rect{stroke:var(--lit);stroke-width:2.4;fill:var(--litbg)}
#qmap .qr.hl .rowbg{fill:var(--litbg)}#qmap .qr.dec .rowbg{fill:transparent;stroke:var(--lit);stroke-width:1.6;stroke-dasharray:4 3}
#qmap .qr.na{opacity:.28}#qmap .qr.na .when{text-decoration:line-through}
.mapkey{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:var(--mute);margin:6px 0}.mapkey b{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px}
footer{max-width:1240px;margin:0 auto;padding:20px max(3vw,16px) 50px;color:var(--mute);font-size:13px}
"""

JS = r"""
const R = ROUTES, fig = document.getElementById("person"), out = document.getElementById("pcard");
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function show(id) {
  document.querySelectorAll(".pick button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.id === id)));
  if (!id) { PERSON = null; fig.classList.remove("on"); out.innerHTML = ""; document.getElementById("edge").value = ""; paintMap(); if (SEL) infoPanel(SEL);
    ["t_nl", "t_li", "t_zh"].forEach(t => document.getElementById(t).textContent = ""); return; }
  const r = R.find(x => x.id === id); if (!r) return;
  fig.classList.add("on");
  fig.querySelectorAll("[data-n]").forEach(g => g.classList.toggle("lit", r.lit.includes(g.dataset.n)));
  fig.querySelectorAll("[data-e]").forEach(g => g.classList.toggle("lit", r.edges.includes(g.dataset.e)));
  document.getElementById("t_nl").textContent = r.liable === false ? "because: " + r.reason : "";
  document.getElementById("t_li").textContent = r.liable ? "because: " + r.reason : "";
  document.getElementById("t_zh").textContent = r.liable ? (r.calc || "") : "";
  const tz = fig.querySelector("#insurance_start_date .sub"); if (tz) tz.textContent = r.ins ? "computed: " + r.ins : "computed: 1st of a month";
  PERSON = id; paintMap(); if (SEL) infoPanel(SEL);
  document.querySelectorAll(".pick button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.id === id)));
  const sel = document.getElementById("edge"); sel.value = R.find(x => x.id === id && !x.src) ? id : "";
  out.innerHTML = `<p class="desc">${esc(r.desc)}</p>
   <div class="srcs">Evidence: ${esc(r.sources.join(", "))}${r.assumed.length ? " · invented for the test (not in the sources): " + esc(r.assumed.join(", ")) : ""}</div>
   <div class="card">
    <div class="kv"><div class="k">Questions asked</div><div class="v">${r.n_q}${r.n_child ? ` <span class="v small">+ ${r.n_child} about children</span>` : ""}</div></div>
    <div class="kv"><div class="k">Source tax</div><div class="v">${r.liable ? "Liable" : "Not liable"}</div><div class="v small">${esc(r.reason)}</div></div>
    <div class="kv"><div class="k">Zurich calculator</div><div class="v">${r.liable ? esc(r.calc) : "not used"}</div></div>
    <div class="kv"><div class="k">Pension insurance starts</div><div class="v">${esc(r.ins)}</div><div class="v small">civil status to the fund: ${esc(r.pf_civil ?? "(none: HR task)")}</div></div>
   </div>
   ${r.tasks.length ? `<div class="kv"><div class="k">Tasks for HR</div><ul>${r.tasks.map(t => `<li>${esc(t)}</li>`).join("")}</ul></div>` : ""}
   <details><summary>The ${r.n_q} questions this person sees, in order</summary><ol>${r.asked.map(a => `<li>${esc(a)}</li>`).join("")}</ol></details>`;
}
const QM = document.getElementById("qmap"), QI = document.getElementById("qinfo");
let PERSON = null, SEL = null;
function paintMap() {
  const r = PERSON ? R.find(x => x.id === PERSON) : null;
  QM.querySelectorAll(".qr").forEach(g => g.classList.toggle("na", !!r && !r.asked_ids.includes(g.dataset.q)));
  QM.querySelectorAll(".hl,.dec,.sel").forEach(g => g.classList.remove("hl", "dec", "sel"));
  if (!SEL) return;
  const on = new Set([SEL]), L = [...QM.querySelectorAll(".ln")];
  const isC = id => !!QM.querySelector(`[data-c="${id}"]`);
  const mark = l => { l.classList.add("hl"); on.add(l.dataset.a); on.add(l.dataset.b); };
  if (QM.querySelector(`[data-r="${SEL}"]`)) L.filter(l => l.dataset.b === SEL).forEach(mark);         // receiver: everything that feeds it
  else {
    L.filter(l => l.dataset.a === SEL || l.dataset.b === SEL).forEach(mark);                           // direct lines
    if (!isC(SEL)) L.filter(l => isC(l.dataset.a) && on.has(l.dataset.a) && l.dataset.a !== SEL).forEach(mark); // question -> computed -> receiver
  }
  QM.querySelectorAll("[data-q],[data-c],[data-r]").forEach(g => { const id = g.dataset.q || g.dataset.c || g.dataset.r; if (on.has(id)) g.classList.add("hl"); });
  const sg = QM.querySelector(`[data-q="${SEL}"],[data-c="${SEL}"],[data-r="${SEL}"]`); if (sg) sg.classList.add("sel");
  const inf = INFO[SEL];
  (inf.decides || []).forEach(t => QM.querySelectorAll(".qr").forEach(g => { if (INFO[g.dataset.q] && INFO[g.dataset.q].title === t) g.classList.add("dec"); }));
}
const tags = a => a && a.length ? `<div class="tagl">${a.map(x => `<span>${esc(x)}</span>`).join("")}</div>` : "–";
function infoPanel(id) {
  const i = INFO[id]; if (!i) return;
  const r = PERSON ? R.find(x => x.id === PERSON) : null;
  const seen = r && INFO[id].kind.startsWith("Q") ? (r.asked_ids.includes(id) ? "asked" : "not asked") : null;
  if (i.kind === "Receiver") {
    QI.innerHTML = `<div class="kind">${i.kind}</div><h4>${esc(i.title)}</h4><dl><dt>Gets data</dt><dd>${i.applies === "true" || i.applies === "True" ? "for everyone" : "only when <code>" + esc(i.applies) + "</code>"}</dd>
      <dt>Built from</dt><dd>${tags(i.inputs)}</dd><dt>Fields (${i.fields.length})</dt><dd>${tags(i.fields)}</dd><dt>File</dt><dd><code>${esc(i.file)}</code></dd></dl>`;
    return;
  }
  QI.innerHTML = `<div class="kind">${esc(i.kind)}${seen ? ` · for this person: <b>${seen}</b>` : ""}</div><h4>${esc(i.title)}</h4>${i.full && i.full !== i.title ? `<div>“${esc(i.full)}”</div>` : ""}
   <dl>${i.when ? `<dt>Asked when</dt><dd>${esc(i.when)}<br><code>${esc(i.expr)}</code></dd>` : ""}
   ${i.compute ? `<dt>Computed as</dt><dd><code>${esc(i.compute)}</code></dd>` : ""}
   ${i.options && i.options.length ? `<dt>Answers</dt><dd>${tags(i.options)}</dd>` : (i.type ? `<dt>Answer type</dt><dd>${esc(i.type)}</dd>` : "")}
   <dt>${i.compute ? "Computed from" : "Depends on"}</dt><dd>${tags(i.reads)}</dd>
   <dt>Feeds (computed)</dt><dd>${tags(i.feeds)}</dd>
   <dt>Who needs it</dt><dd>${tags(i.needs)}</dd>
   ${i.decides.length ? `<dt>Decides whether these are asked (dashed outline)</dt><dd>${tags(i.decides)}</dd>` : ""}
   <dt>Evidence</dt><dd>${tags(i.evidence)}</dd><dt>File</dt><dd><code>${esc(i.file)}</code></dd></dl>`;
}
function select(id) { SEL = id; paintMap(); infoPanel(id); }
QM.addEventListener("click", e => { const g = e.target.closest("[data-q],[data-c],[data-r]"); if (g) select(g.dataset.q || g.dataset.c || g.dataset.r); });
QM.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { const g = e.target.closest("[data-q],[data-c],[data-r]"); if (g) { e.preventDefault(); select(g.dataset.q || g.dataset.c || g.dataset.r); } } });
const pk = document.getElementById("pick");
pk.addEventListener("click", e => { const b = e.target.closest("button"); if (b) show(b.dataset.id || ""); });
document.getElementById("edge").addEventListener("change", e => e.target.value && show(e.target.value));
show(DEFAULT);
select("source_tax_liable");
"""


def stage_table():
    rows = [
        ("0 Ingest", "both", "the three raw sources", "Crawls every path of the live calculator (Playwright), numbers the meeting turns, a vision agent transcribes each screenshot verbatim",
         "<code>sources/S1–S3</code>: citable units + <code>snapshot.meta</code>", "transcription re-checked against the images; fingerprints written",
         "“Proof for every line” needs addresses. The calculator is explored mechanically, so its logic is observed, not guessed."),
        ("1 Extract", "ai", "one normalised source each", "Three agents in parallel write atomic claims: statement, verbatim quote, evidence id, who needs it, corrections (<code>supersedes</code>)",
         "<code>work/01-claims/S1–S3.yaml</code> (197 claims)", "<code>check_claims.py</code>: every quote verbatim in its unit; every unit covered or explained",
         "Keeps each source’s voice separate and every fact checkable on its own."),
        ("2 Reconcile", "ai", "all claims", "Merges facts into one “ask once” model, finds conflicts and gaps between sources, walks the named persons through the draft rules, proposes decisions",
         "<code>work/02-model/</code>: concepts, conflicts, gaps, proposals, claim map", "<code>check_model.py</code>: every claim mapped to something",
         "This is where three consumers asking the same fact becomes one question."),
        ("3 Decide", "human", "conflicts, gaps, proposals", "You decide the product calls (granularity, which source wins, interim behaviour)",
         "<code>work/03-decisions/decisions.md</code> (22) + open questions (13)", "every proposal decided, or an open question with interim behaviour",
         "Agents propose; people decide. Nothing important is decided silently."),
        ("4 Generate", "ai", "model + decisions", "Writes the requirements in a fixed format: one file per question with machine-readable conditions, steps, mappings for each receiver, test persons",
         "<code>requirements/onboarding/</code>", "<code>lint.py</code>, <code>run_checks.py</code>; loops until green",
         "A fixed format can be checked by code and executed."),
        ("5 Verify", "both", "the requirements", "Code executes the requirements (test persons, calculator replay, 3,000 random persons, mutation test); three independent agents review evidence, buildability, privacy",
         "<code>reports/</code>", "0 unsupported claims, 0 questions an engineer would have to ask, 0 over-asked questions",
         "Code proves consistency; reviewers catch meaning. Findings go back to stage 4, product questions to stage 3."),
    ]
    h = ["<div class='tw'><table><thead><tr><th>Stage</th><th>Done by</th><th>Reads</th><th>Does</th><th>Writes</th><th>Gate (must be green)</th><th>Why this stage</th></tr></thead><tbody>"]
    for s, w, r, d, o, g, y in rows:
        h.append(f"<tr><td><b>{s}</b></td><td><span class='who {w}'>{WHO[w]}</span></td><td>{r}</td><td>{d}</td><td>{o}</td><td>{g}</td><td>{y}</td></tr>")
    return "".join(h) + "</tbody></table></div>"


CHANGES = [
    ("A question is added to the calculator", "re-crawl: new question in <code>questions.md</code>", "lint: calculator question not mapped · replay: calculator asks something we do not answer",
     "new claim → new concept → (decision if needed) → new question file + mapping; persons that reach it get updated expectations"),
    ("A question is removed from the calculator", "re-crawl", "lint: mapping points to a question that no longer exists",
     "mapping removed; if no receiver needs the question any more, lint’s “nobody reads it” check flags the question, and it is removed"),
    ("A rule changes in the HR process (e.g. new C-permit rule)", "new meeting transcript → new turns", "test persons that depend on the rule fail",
     "claims superseded → rule rewritten → human confirms → expectations updated, everything green again"),
    ("A new condition (e.g. new civil status in the portal)", "new screenshot → transcription diff", "lint / fuzz: an answer with no allowed value for a receiver",
     "new option or HR task; open question if the meaning is unclear"),
    ("A new source (S4, e.g. a payroll system)", "new ingest script, new snapshot", "every existing gate still applies; S4 gets coverage checking",
     "extract S4 → reconcile with the existing model (the 'ask once' merge) → new receiver mapping file"),
]


def change_table():
    h = ["<div class='tw'><table><thead><tr><th>What changes</th><th>How we notice</th><th>Which check turns red</th><th>How it becomes correct again</th></tr></thead><tbody>"]
    for row in CHANGES:
        h.append("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>")
    return "".join(h) + "</tbody></table></div>"


src_people = [r for r in ROUTES if not r["id"].startswith("edge_")]
edge_people = [r for r in ROUTES if r["id"].startswith("edge_")]
for r in src_people:
    r["src"] = True


def short(r):
    n = r["first"] if r["first"] and r["first"] not in ("Test", "Max") else r["id"].split("_")[0].capitalize()
    if r["id"].startswith("liechtenstein"):
        n = "LI worker, " + {"liechtenstein_daily_return": "returns daily", "liechtenstein_over_45_days": "> 45 days away",
                             "liechtenstein_45_days_or_fewer": "≤ 45 days away"}.get(r["id"], "")
    return n


picks = '<button type="button" data-id="">Nobody: show everything</button>' + "".join(f'<button type="button" data-id="{esc(r["id"])}" title="{esc(r["desc"])}">{esc(short(r))}</button>' for r in src_people)
edge_sel = '<select id="edge" aria-label="Edge cases"><option value="">Edge cases …</option>' + "".join(
    f'<option value="{esc(r["id"])}">{esc(r["desc"])}</option>' for r in edge_people) + "</select>"

n_questions = len([i for i, f in S.items.items() if f["kind"] == "question"])
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>How the Pipeline Works</title><style>{CSS}</style></head><body>
<header>
<h1>How the pipeline works, and how a person goes through it</h1>
<p class="lede">Three sources go in. Six stages turn them into onboarding requirements, and every stage leaves a file that code checks before the next stage starts. Then the requirements are run like a program: on 27 test persons and 3,000 random ones.</p>
<div class="legend"><span><i class="sw" style="border-color:var(--code)"></i>Code: deterministic, no judgement</span><span><i class="sw" style="border-color:var(--ai)"></i>AI agent: reading and writing</span><span><i class="sw" style="border-color:var(--human)"></i>Human: decisions</span><span><i class="sw" style="border-color:var(--ink);border-style:dashed"></i>Gate: must be green</span></div>
</header>

<section>
<h2>1 · The pipeline: what does what, based on what</h2>
<figure><div class="fig">{fig_pipeline()}</div>
<figcaption>Each stage reads only the previous stage’s output (diagonal arrows) and writes one output (down). The dashed box under each output is the gate: code that must pass before the next stage starts. The orange arrows are the review loop: findings go back to the writer, and anything that changes what we ask goes back to you.</figcaption></figure>
{stage_table()}
</section>

<section>
<h2>2 · How one person goes through the form</h2>
<p>The requirements say which of the {n_questions} questions a person sees. Most are asked only under a condition. Pick a person: their route lights up, computed by running the requirements on their answers.</p>
<div class="pick" id="pick">{picks}{edge_sel}</div>
<div id="pcard"></div>
<figure><div class="fig">{fig_person().replace('<svg ', '<svg id="person" ', 1)}</div>
<figcaption>Rectangles are questions; dashed shapes are computed, never asked. Step 5 decides source tax: anyone living abroad is always liable (D-01). In Switzerland, Swiss citizens and C-permit holders are not liable, and neither is someone whose spouse lives here and is Swiss or has a C permit (S3:T-44). Only liable people get step 6, and only they are run through the Zurich calculator.</figcaption></figure>
</section>

<section>
<h2>3 · Every question: when it is asked, and who needs it</h2>
<p>All {n_questions} questions in the order the form asks them. The coloured text says when each one is shown. Lines run to what uses the answer: a computed value or a receiver. <b>Click any question, computed value or receiver</b> to follow its lines and see the rule and the evidence. The person picked above greys out the questions they never see.</p>
<div class="mapkey"><span><b style="background:var(--mute)"></b>everyone</span><span><b style="background:var(--code)"></b>only some residents of Switzerland</span><span><b style="background:var(--ink)"></b>only married / partnered</span><span><b style="background:var(--human)"></b>only if liable for source tax</span><span><b style="background:var(--ai)"></b>asked per child</span></div>
<div class="qgrid"><figure style="margin:0"><div class="fig">{qmap().replace('<svg ', '<svg id="qmap" ', 1)}</div></figure><aside id="qinfo"></aside></div>
</section>

<section>
<h2>4 · How persons check the requirements</h2>
<p>The same persons are the test suite. Each one has an expected outcome taken from the sources (Julia’s insurance starts 1 April, Maria pays no source tax, …). The requirements are executed for each person and the outcome is compared.</p>
<figure><div class="fig">{fig_checks()}</div>
<figcaption>Expected outcomes come from the sources, not from the requirements, so a wrong rule turns a check red. The calculator replay uses the real Zurich calculator’s logic, recorded by the crawl.</figcaption></figure>
</section>

<section>
<h2>5 · When a source changes</h2>
<figure><div class="fig">{fig_change()}</div>
<figcaption>Every requirement line cites source units, so a change in a unit points straight at the files that depend on it.</figcaption></figure>
{change_table()}
</section>
<section>
<h2>6 · Key design decisions, and why</h2>
{decision_tables()}
</section>
<footer>Generated by <code>pipeline/render/build_flow.py</code>. The person routes are computed from <code>requirements/onboarding/</code> with the same engine as the checks.</footer>
<script>const ROUTES = {json.dumps(ROUTES, ensure_ascii=False)};
const DEFAULT = "tomas_spouse_exception";
const INFO = {json.dumps(INFO, ensure_ascii=False)};
{JS}</script>
</body></html>
"""
out = ROOT / "docs" / "pipeline-flow.html"
out.write_text(page)
print(f"flow: {len(ROUTES)} person routes -> {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


# ------------------------------------------------------------------ docs/PIPELINE.md: the same story for GitHub (Mermaid + tables)
MERMAID_PIPELINE = r'''```mermaid
flowchart TB
  S1["<b>S1</b> Zurich source-tax calculator<br/>live website"]:::src
  S2["<b>S2</b> Pension fund portal<br/>7 screenshots"]:::src
  S3["<b>S3</b> HR meeting<br/>PDF transcript"]:::src
  S1 & S2 & S3 --> P0
  P0["<b>0 · Ingest</b> · code + vision agent<br/>crawl every calculator state, number the meeting turns,<br/>transcribe the screenshots verbatim"]:::code
  P0 -->|writes| O0[/"<b>sources/S1–S3</b>: every unit has an id<br/>✓ snapshot.meta fingerprints"/]:::art
  O0 -->|read by| P1["<b>1 · Extract</b> · 3 AI agents, one per source<br/>atomic claims with a verbatim quote and who needs it"]:::ai
  P1 -->|writes| O1[/"<b>work/01-claims</b>: 197 claims<br/>✓ check_claims.py: quotes verbatim, 100% of units covered"/]:::art
  O1 -->|read by| P2["<b>2 · Reconcile</b> · 1 AI agent<br/>one 'ask once' data model, conflicts, gaps, proposals"]:::ai
  P2 -->|writes| O2[/"<b>work/02-model</b><br/>✓ check_model.py: 197 / 197 claims accounted for"/]:::art
  O2 -->|read by| P3["<b>3 · Decide</b> · human<br/>product calls the sources leave open"]:::human
  P3 -->|writes| O3[/"<b>decisions.md</b>: 22 decisions, 13 open questions<br/>✓ every proposal decided or an open question"/]:::art
  O3 -->|read by| P4["<b>4 · Generate</b> · 1 AI agent<br/>one file per question, steps, hand-over mappings, test persons"]:::ai
  P4 -->|writes| O4[/"<b>requirements/onboarding</b><br/>✓ lint.py + run_checks.py"/]:::art
  O4 -->|read by| P5["<b>5 · Verify</b> · code + 3 AI reviewers<br/>run the requirements on persons; review evidence, buildability, privacy"]:::both
  P5 -->|writes| O5[/"<b>reports/</b><br/>✓ 0 unsupported · 0 blocking · 0 over-asked"/]:::art
  P5 -. "findings: writer fixes, rerun" .-> P4
  P5 -. "changes what we ask? the human decides" .-> P3
  classDef src fill:#ece7de,stroke:#8a8275,color:#171512
  classDef art fill:#f7f4ee,stroke:#171512,color:#171512
  classDef code fill:#e6efff,stroke:#2459a8,stroke-width:2px,color:#171512
  classDef ai fill:#f1e8ff,stroke:#7840b5,stroke-width:2px,color:#171512
  classDef human fill:#ffeadf,stroke:#b9481d,stroke-width:2px,color:#171512
  classDef both fill:#eee9ff,stroke:#2459a8,stroke-width:2px,stroke-dasharray:6 3,color:#171512
```'''

MERMAID_PERSON = r'''```mermaid
flowchart TB
  A["<b>1 Start date</b><br/>first working day → insurance start computed (a 1st)"] --> B["<b>2 About you</b><br/>first name, last name, date of birth"]
  B --> C["<b>3 Home address</b><br/>street, number, postcode, town, country<br/>+ canton, only if the country is Switzerland"]
  C --> D["<b>4 Family</b><br/>civil status<br/>+ spouse's date of birth, only if married or registered partnership"]
  D --> L{"Lives in<br/>Switzerland?<br/><i>computed</i>"}
  L -- no --> LIAB
  L -- yes --> SW{"<b>5</b> Swiss<br/>citizen?"}
  SW -- yes --> NOT
  SW -- no --> CP{"C permit?"}
  CP -- yes --> NOT
  CP -- no --> MA{"Married or<br/>partnered?<br/><i>computed</i>"}
  MA -- no --> LIAB
  MA -- yes --> SL{"Spouse lives in<br/>Switzerland?"}
  SL -- no --> LIAB
  SL -- yes --> SS{"Spouse<br/>Swiss?"}
  SS -- yes --> NOT
  SS -- no --> SC{"Spouse has<br/>C permit?"}
  SC -- yes --> NOT
  SC -- no --> LIAB
  LIAB(["<b>LIABLE</b> for source tax"]):::liab --> T["<b>6 Source tax</b><br/>church member? · spouse has income? (if married)<br/>children: 2–9 questions per child<br/>Germany: daily return, certificate, &gt;60 days · Liechtenstein: daily return, &gt;45 days"]
  NOT(["<b>NOT LIABLE</b>: step 6 skipped"]):::notl --> F
  T --> F["<b>7 Summary and confirm</b><br/>+ notice 'bring your permit' if not Swiss or living abroad"]
  F --> PF[["Pension fund<br/>name, date of birth, canton, insurance start, civil status, spouse's date of birth"]]:::out
  F --> HR[["HR record + tasks<br/>address, start date, liable + reason, follow-ups"]]:::out
  F -->|only if liable| ZH[["Zurich calculator<br/>HR enters our answers → tariff"]]:::out
  class A,B,C,D,T,F step
  class L,SW,CP,MA,SL,SS,SC dec
  classDef step fill:#ffffff,stroke:#171512,stroke-width:1.5px,color:#171512
  classDef dec fill:#ffffff,stroke:#625c54,stroke-width:1.5px,color:#171512
  classDef liab fill:#ffeadf,stroke:#b9481d,stroke-width:2px,color:#171512
  classDef notl fill:#e6efff,stroke:#2459a8,stroke-width:2px,color:#171512
  classDef out fill:#dff4ec,stroke:#0b7a5a,stroke-width:2px,color:#171512
```'''

MERMAID_CHECKS = r'''```mermaid
flowchart LR
  P["<b>27 test persons</b><br/>10 from the sources, 17 edge cases<br/>expected outcome taken from the sources"] --> SIM
  R["<b>3,000 random persons</b><br/>random answers to every question shown"] --> SIM
  SIM["<b>Form simulation</b><br/>runs the conditions in requirements/<br/>(same logic as the prototype)"] --> C1["expected values, asked / not asked<br/>✓ 27 / 27"]
  SIM --> C2["hand-overs complete, insurance start a 1st<br/>✓ 0 problems"]
  SIM --> C3["calculator replay on the crawled calculator<br/>✓ every liable person reaches a result"]
  M["<b>Testing the tests</b><br/>10 injected mistakes"] -->|each must turn a check red ✓ 10 / 10| SIM
  classDef default fill:#ffffff,stroke:#171512,color:#171512
```'''

MERMAID_CHANGE = r'''```mermaid
flowchart LR
  A["<b>Detect</b><br/>re-crawl / new file<br/>snapshot.meta differs"] --> B["<b>Localise</b><br/>changed units → claims and<br/>requirement files citing them"]
  B --> C["<b>Rerun</b><br/>only affected stages:<br/>extract → reconcile → generate"]:::ai
  C --> D["<b>Decide</b><br/>changes what we ask?<br/>the human decides"]:::human
  D --> E["<b>Re-prove</b><br/>same gates: lint, test persons,<br/>replay, fuzz"]
  E --> F["<b>Hand over</b><br/>git diff requirements/<br/>= the change for engineering"]
  classDef default fill:#ffffff,stroke:#171512,color:#171512
  classDef ai fill:#f1e8ff,stroke:#7840b5,stroke-width:2px,color:#171512
  classDef human fill:#ffeadf,stroke:#b9481d,stroke-width:2px,color:#171512
```'''


def md_tables():
    order = S.ordered([i for i, f in S.items.items() if f["kind"] in ("question", "notice")])
    titles = {st["id"]: st.get("title", st["id"]) for st in S.process.get("steps", [])}
    dv = {i for i, f in S.items.items() if f["kind"] == "derived"}

    def receivers(i, seen=None):
        out = []
        for t in S.items[i].get("used_by") or []:
            if t in RECV:
                out.append(RECV[t])
            elif t in dv:
                out += [r for r in receivers(t) if r not in out]
        return out

    q = ["| # | Step | Question | Asked when | Feeds (computed) | Who needs it |", "|---|---|---|---|---|---|"]
    n = 0
    for i in order:
        n += 1
        lab, when, cat = PLAIN[i]
        feeds = ", ".join(DERIVED_PLAIN[t] for t in S.items[i].get("used_by") or [] if t in dv) or "–"
        q.append(f"| {n} | {titles.get(S.items[i].get('step'), '')} | {'↳ ' if S.items[i].get('parent_list') else ''}"
                 f"[{lab}](../{S.paths[i].relative_to(ROOT).as_posix()}) | {when} | {feeds} | {', '.join(receivers(i)) or '–'} |")
    d = ["| Computed value | Computed from | Who needs it |", "|---|---|---|"]
    for i in S.ordered(sorted(dv)):
        ins = [PLAIN[x][0] for x in order if i in (S.items[x].get("used_by") or [])]
        ins += [DERIVED_PLAIN[x] for x in sorted(dv) if i in (S.items[x].get("used_by") or [])]
        d.append(f"| [{DERIVED_PLAIN[i]}](../{S.paths[i].relative_to(ROOT).as_posix()}) | {', '.join(ins) or 'constant'} | "
                 f"{', '.join(RECV[t] for t in S.items[i].get('used_by') or [] if t in RECV) or '–'} |")
    return "\n".join(q), "\n".join(d)


qt, dt = md_tables()
md = f"""# How the pipeline works, in pictures

<!-- generated by pipeline/render/build_flow.py (make flow); do not edit by hand -->

The interactive version of this page (click a person and their route lights up; click a question and follow its lines)
live at **[selcuk1999.github.io/lonio-onboarding-requirements/docs/pipeline-flow.html](https://selcuk1999.github.io/lonio-onboarding-requirements/docs/pipeline-flow.html)** (source: [`pipeline-flow.html`](pipeline-flow.html)).

**Legend:** blue = code (deterministic, no judgement) · violet = AI agent (reading, writing) · orange = human (decisions)
· ✓ = gate: code that must pass before the next stage starts.

## 1. The pipeline: what does what, based on what

Each stage reads only the previous stage's output and writes one output. A gate checks that output before the next stage
may start. Dotted arrows are the review loop: findings go back to the writer; anything that changes what we ask goes back to the human.

{MERMAID_PIPELINE}

![The pipeline](img/pipeline.png)

## 2. How one person goes through the form

Seven steps. Steps 5 and 6 are conditional: step 5 decides whether the person pays source tax (D-01, D-10, S3:T-44),
and only liable people see step 6 and are run through the Zurich calculator.

{MERMAID_PERSON}

The interactive page shows the route of each test person, computed by running the requirements on their answers, for
example Tomás (Brazilian, B permit, Swiss wife: not liable):

![Tomás's route through the form](img/person-route.png)

## 3. Every question: when it is asked, and who needs it

Generated from `requirements/onboarding/`. "Who needs it" includes receivers reached through a computed value
(e.g. Country → *Lives in Switzerland* → Zurich calculator).

{qt}

**Computed values** (never asked):

{dt}

![Question map](img/question-map.png)

## 4. How persons check the requirements

The persons are the test suite. Their expected outcomes come from the sources, not from the requirements, so a wrong
rule turns a check red.

{MERMAID_CHECKS}

## 5. When a source changes

Every requirement line cites source units, so a change in a unit points straight at the files that depend on it.

{MERMAID_CHANGE}

| What changes | How we notice | Which check turns red | How it becomes correct again |
|---|---|---|---|
""" + "\n".join("| " + " | ".join(c.replace("<code>", "`").replace("</code>", "`") for c in row) + " |" for row in CHANGES) + """

## 6. Key design decisions, and why

**The product: what we ask**

| Decision | Why | Ref |
|---|---|---|
""" + "\n".join(f"| **{t}** | {w} | {r} |" for t, w, r in DECISIONS) + """

**The pipeline: how we make sure it is right**

| Decision | Why |
|---|---|
""" + "\n".join(f"| **{t}** | {w} |" for t, w in PIPE_DECISIONS) + "\n"
(ROOT / "docs" / "PIPELINE.md").write_text(md)
print("docs/PIPELINE.md written")
