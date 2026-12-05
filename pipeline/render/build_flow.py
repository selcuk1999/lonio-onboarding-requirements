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
    return {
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
footer{max-width:1240px;margin:0 auto;padding:20px max(3vw,16px) 50px;color:var(--mute);font-size:13px}
"""

JS = r"""
const R = ROUTES, fig = document.getElementById("person"), out = document.getElementById("pcard");
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function show(id) {
  const r = R.find(x => x.id === id); if (!r) return;
  fig.classList.add("on");
  fig.querySelectorAll("[data-n]").forEach(g => g.classList.toggle("lit", r.lit.includes(g.dataset.n)));
  fig.querySelectorAll("[data-e]").forEach(g => g.classList.toggle("lit", r.edges.includes(g.dataset.e)));
  document.getElementById("t_nl").textContent = r.liable === false ? "because: " + r.reason : "";
  document.getElementById("t_li").textContent = r.liable ? "because: " + r.reason : "";
  document.getElementById("t_zh").textContent = r.liable ? (r.calc || "") : "";
  const tz = fig.querySelector("#insurance_start_date .sub"); if (tz) tz.textContent = r.ins ? "computed: " + r.ins : "computed: 1st of a month";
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
const pk = document.getElementById("pick");
pk.addEventListener("click", e => { const b = e.target.closest("button"); if (b) show(b.dataset.id); });
document.getElementById("edge").addEventListener("change", e => e.target.value && show(e.target.value));
show(DEFAULT);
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


picks = "".join(f'<button type="button" data-id="{esc(r["id"])}" title="{esc(r["desc"])}">{esc(short(r))}</button>' for r in src_people)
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
<h2>3 · How persons check the requirements</h2>
<p>The same persons are the test suite. Each one has an expected outcome taken from the sources (Julia’s insurance starts 1 April, Maria pays no source tax, …). The requirements are executed for each person and the outcome is compared.</p>
<figure><div class="fig">{fig_checks()}</div>
<figcaption>Expected outcomes come from the sources, not from the requirements, so a wrong rule turns a check red. The calculator replay uses the real Zurich calculator’s logic, recorded by the crawl.</figcaption></figure>
</section>

<section>
<h2>4 · When a source changes</h2>
<figure><div class="fig">{fig_change()}</div>
<figcaption>Every requirement line cites source units, so a change in a unit points straight at the files that depend on it.</figcaption></figure>
{change_table()}
</section>
<footer>Generated by <code>pipeline/render/build_flow.py</code>. The person routes are computed from <code>requirements/onboarding/</code> with the same engine as the checks.</footer>
<script>const ROUTES = {json.dumps(ROUTES, ensure_ascii=False)};
const DEFAULT = "tomas_spouse_exception";
{JS}</script>
</body></html>
"""
out = ROOT / "docs" / "pipeline-flow.html"
out.write_text(page)
print(f"flow: {len(ROUTES)} person routes -> {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
