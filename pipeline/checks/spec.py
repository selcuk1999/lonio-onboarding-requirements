"""
Loads a requirements package (requirements/<process>/) into Python objects, and
runs a form fill: given a person's answers, which questions are asked, which are
required, and what every derived value becomes. Used by lint, scenarios, fuzz and replay.
"""
import pathlib, re, yaml
from expr import evaluate, names

ROOT = pathlib.Path(__file__).resolve().parents[2]


def read_front_matter(path):
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path}: no YAML front matter")
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


class Spec:
    def __init__(self, process="onboarding"):
        self.dir = ROOT / "requirements" / process
        self.items, self.bodies, self.paths = {}, {}, {}
        for sub in ("fields", "derived", "notices"):
            for p in sorted((self.dir / sub).glob("*.md")):
                fm, body = read_front_matter(p)
                iid = fm.get("id", p.stem)
                self.items[iid] = fm
                self.bodies[iid] = body
                self.paths[iid] = p
        self.outputs = {}
        for p in sorted((self.dir / "outputs").glob("*.md")):
            fm, body = read_front_matter(p)
            self.outputs[fm.get("id", p.stem)] = fm
            self.paths["output:" + fm.get("id", p.stem)] = p
        pm = self.dir / "process.md"
        self.process = read_front_matter(pm)[0] if pm.exists() else {}

    # ------------------------------------------------------------------ helpers
    def kind(self, iid):
        return self.items[iid].get("kind")

    def top_level(self):
        return [i for i, f in self.items.items() if not f.get("parent_list")]

    def list_items(self, list_id):
        return [i for i, f in self.items.items() if f.get("parent_list") == list_id]

    def step_order(self):
        steps = self.process.get("steps", [])
        return {s["id"]: n for n, s in enumerate(steps)}

    def ordered(self, ids):
        so = self.step_order()
        return sorted(ids, key=lambda i: (so.get(self.items[i].get("step"), 999), self.items[i].get("order", 0), i))

    # ------------------------------------------------------------------ fill
    def fill(self, answers: dict, strict=True):
        """
        Simulate the form. Returns dict with:
          values   id -> value for every item (None when not asked / not computable)
          asked    set of question ids shown
          required set of question ids that must not be empty
          missing  required questions without an answer
          extra    answers given for questions that are not asked (would be over-collection)
          items    for list questions: list of per-entry results (same shape)
        Iterates to a fixed point so ordering of files does not matter.
        """
        ids = self.top_level()
        return self._fill(ids, answers, outer={}, strict=strict)

    def _fill(self, ids, answers, outer, strict):
        env = dict(outer)
        for i in ids:
            env[i] = None
        asked, required, entries = set(), set(), {}
        for _ in range(len(ids) + 3):
            before = dict(env)
            for i in ids:
                f = self.items[i]
                k = f.get("kind")
                if k in ("question", "notice"):
                    try:
                        show = bool(evaluate(f.get("ask_when", "true"), env, asked))
                    except TypeError:
                        show = False
                    if show:
                        asked.add(i)
                        if k == "question":
                            if f.get("type") == "list":
                                raw = answers.get(i) or []
                                sub = [self._fill(self.list_items(i), e, outer=env, strict=strict) for e in raw]
                                entries[i] = sub
                                env[i] = [s["values"] for s in sub]
                            else:
                                env[i] = answers.get(i)
                    else:
                        asked.discard(i)
                        env[i] = None
                elif k == "derived":
                    try:
                        env[i] = evaluate(f["compute"], env, asked)
                    except (TypeError, ValueError, AttributeError, KeyError):
                        env[i] = None
            if env == before:
                break
        for i in asked:
            f = self.items[i]
            if f.get("kind") == "question":
                try:
                    if evaluate(f.get("required_when", "true"), env, asked):
                        required.add(i)
                except TypeError:
                    pass
        missing = sorted(i for i in required if env.get(i) in (None, "") and self.items[i].get("type") != "list")
        # required answers missing inside list entries (e.g. a child) count too: children[2].child_group
        for lid, subs in entries.items():
            for k, sub in enumerate(subs, 1):
                missing += [f"{lid}[{k}].{m}" for m in sub["missing"]]
        extra = sorted(i for i in answers if i in ids and i not in asked and answers[i] not in (None, [], ""))
        return {"values": {i: env[i] for i in ids}, "asked": asked, "required": required,
                "missing": missing, "extra": extra, "entries": entries}

    def depends_on_actual(self, iid):
        f = self.items[iid]
        used = set()
        for key in ("ask_when", "required_when", "compute"):
            if key in f and f[key] is not None:
                used |= names(str(f[key]))
        for v in f.get("validation") or []:
            used |= names(str(v.get("rule", "True"))) - {"value"}
        return used
