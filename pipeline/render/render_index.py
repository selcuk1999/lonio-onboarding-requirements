#!/usr/bin/env python3
"""
Regenerate the index tables in requirements/<process>/README.md from the item front matter.
Only the tables under "## Index of questions and notices" and "## Index of derived values" are replaced;
all prose stays as written. Deterministic: run after any change to items.

  python3 pipeline/render/render_index.py [process]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "checks"))
from spec import Spec

S = Spec(sys.argv[1] if len(sys.argv) > 1 else "onboarding")
esc = lambda x: str(x).replace("|", "\\|").replace("\n", " ")
rel = lambda i: S.paths[i].relative_to(S.dir).as_posix()

q = ["| Step | Order | Id | Kind | Type | Label | Asked when (`ask_when`) | Required when | Used by |",
     "|---|---|---|---|---|---|---|---|---|"]
for i in S.ordered([i for i, f in S.items.items() if f.get("kind") in ("question", "notice")]):
    f = S.items[i]
    q.append(f"| `{f.get('step')}` | {f.get('order')} | [`{i}`]({rel(i)}) | {f['kind']} | {f.get('type', '')} | "
             f"{esc(f.get('label', ''))} | `{esc(f.get('ask_when'))}` | `{esc(f.get('required_when', ''))}` | "
             f"{', '.join(f.get('used_by') or [])} |")
d = ["| Id | Type | Compute | Used by |", "|---|---|---|---|"]
for i in sorted(i for i, f in S.items.items() if f.get("kind") == "derived"):
    f = S.items[i]
    d.append(f"| [`{i}`]({rel(i)}) | {f.get('type')} | `{esc(f.get('compute'))}` | {', '.join(f.get('used_by') or [])} |")

p = S.dir / "README.md"
s = p.read_text()
def replace_table(text, heading, rows):
    m = re.search(rf"(^## {re.escape(heading)}[^\n]*\n)((?:\|[^\n]*\n)+)", text, re.M)
    if not m:
        raise SystemExit(f"heading not found: {heading}")
    return text[:m.start(2)] + "\n".join(rows) + "\n" + text[m.end(2):]
s = replace_table(s, "Index of questions and notices", q)
s = replace_table(s, "Index of derived values", d)
p.write_text(s)
print(f"index: {len(q) - 2} questions/notices, {len(d) - 2} derived values -> {p}")
