# Review history

Stage 5 runs three independent reviewers after the deterministic gates are green. Findings go back to the writer
(wording, format) or to the human first (anything that changes what we ask, of whom, or when).

| Round | Evidence audit | Cold build (blocking questions) | Privacy review | Deterministic gates |
|---|---|---|---|---|
| 1 ([reports](round-1/)) | 96 supported · 33 decided · **5 weak · 3 unsupported** · 0 distorted · 0 lost | **3** (platform interface, edits after submission, German calculator texts outside the package) + 7 contradictions | 33 OK · **1 over-asked** (partner DOB) · 1 sensitive | green |
| → human | 3 new decisions: D-20 scope boundary to the platform, D-21 edits until day 1, D-22 accept partner DOB over-ask | | | |
| → writer | fix round 1: removed invented rules (moved UX choices to "Builder defaults"), made the calculator mapping self-contained (German texts and options), cited calculator end states, fixed all contradictions | | | |
| 2 (this folder) | 59 supported · 52 decided · **0 weak · 0 unsupported · 0 distorted · 0 lost** | **0** (3 non-blocking ambiguities, 2 fixed directly) | 34 OK · 0 over-asked · 1 sensitive (handled minimally) | green · mutation test 10/10 |

## The pipeline got stronger during the run
Reviewers and agents found weaknesses in the **checks**, not only in the requirements. Each one became a permanent rule:

| Found by | Weakness | Fix |
|---|---|---|
| calculator claim-extractor | per-child calculator conditions dropped the person context (civil status changes the child block) | `calculator_to_md.py` keeps person answers in child conditions |
| requirements-writer | fuzz never completed child entries; missing answers inside a child entry were not reported | `spec.py` reports `children[k].x` missing; fuzz completes entries |
| requirements-writer | replay only walked the first child | every child is walked through the calculator's child block |
| requirements-writer | fuzz not reproducible with the same seed | deterministic iteration order |
| requirements-writer | scenarios without an expected result were not replayed | always replay when the calculator applies |
| evidence-auditor | calculator results inside the child block were not citable in the normalised sources | new `leaves.md` (every end state) |
| evidence-auditor | D-14 rested on an agent's statement | `verify_d14.py` proves it from the crawl (60/60) |
| cold-builder | `used_by` lists incomplete | lint rule: `used_by` must list every item that reads it |
