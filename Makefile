# Deterministic parts of the pipeline. The AI stages are run by Claude Code (see CLAUDE.md, /run-pipeline).
PROCESS ?= onboarding

.PHONY: ingest crawl check-claims check-model lint checks mutation verify diff-sources prototype flow

## Stage 0: re-ingest all sources (crawl takes ~6 min)
ingest: crawl
	python3 pipeline/ingest/transcript_to_turns.py
	python3 pipeline/ingest/snapshot_files.py sources/raw/S2-pension-portal sources/S2-pension-portal

crawl:
	node pipeline/ingest/crawl_calculator.js --workers 10
	python3 pipeline/ingest/calculator_to_md.py

## Stage 1 gate
check-claims:
	cd pipeline/checks && python3 check_claims.py ../../work/01-claims/*.yaml

## Stage 2 gate
check-model:
	python3 pipeline/checks/check_model.py

## Stage 5 deterministic gates
index:
	python3 pipeline/render/render_index.py $(PROCESS)

lint:
	python3 pipeline/checks/lint.py $(PROCESS)

checks:
	python3 pipeline/checks/run_checks.py $(PROCESS) --fuzz 3000

mutation:
	python3 pipeline/checks/mutation_test.py $(PROCESS)

verify: check-claims check-model lint checks mutation

## Clickable prototype generated from the requirements (open prototype/index.html in a browser)
prototype:
	python3 pipeline/render/build_prototype.py $(PROCESS)
	node pipeline/render/check_prototype.js

## Diagram page: how the pipeline works and how each person goes through the form
flow:
	python3 pipeline/render/build_flow.py

## What changed in the sources since the last committed ingest?
diff-sources:
	git diff --stat -- sources/
	git diff -- sources/*/snapshot.meta sources/S3-hr-meeting/turns.md sources/S1-zh-calculator/questions.md sources/S2-pension-portal/screens.md
