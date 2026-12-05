# Requirements pipeline — instructions for Claude Code

This repository turns raw sources (meetings, portals, calculators) into requirements that build
agents can implement without asking questions. Read `README.md` for the why; this file is the how.

## Stages and agents

| Stage | Who | In → Out | Gate (must be green before the next stage) |
|---|---|---|---|
| 0 Ingest | scripts + `portal-transcriber` | `sources/raw/*`, live calculator → `sources/S*/` | `snapshot.meta` written; `<!-- verified -->` in screens.md |
| 1 Extract | `claim-extractor` ×1 per source (in parallel) | `sources/S*/` → `work/01-claims/S*.yaml` | `make check-claims` |
| 2 Reconcile | `reconciler` | `work/01-claims/` → `work/02-model/` | `make check-model` |
| 3 Decide | **human** | `work/02-model/decisions-proposed.md` → `work/03-decisions/decisions.md` | every D- has `Status: decided` or is turned into an open question |
| 4 Generate | `requirements-writer` | model + decisions → `requirements/<process>/` | `make lint checks` |
| 5 Verify | `evidence-auditor`, `cold-builder`, `privacy-reviewer` (in parallel) | requirements → `reports/` | 0 UNSUPPORTED/DISTORTED, 0 blocking questions, 0 OVER-ASKED/NOT NEEDED |

If a stage-5 report has findings, send them back to the `requirements-writer` (findings
that need a product call go to the human first), then rerun stage 5. Maximum 3 rounds, then escalate to the human.

## Rules for every agent
- The sources are the truth, even where they differ from real Swiss law. No outside knowledge.
- Every statement cites evidence (`S1:`, `S2:`, `S3:` refs) or a human decision (`D-nn`).
- Never edit the checks to make them pass. Never edit `sources/` by hand (they are generated).
- Agents propose; the human decides. Product decisions are never taken silently inside generated text.

## Commands
- `/run-pipeline`: full run, stage 0 to 5.
- `/source-changed <source>`: incremental rerun after a source changed (see the command for the steps).
