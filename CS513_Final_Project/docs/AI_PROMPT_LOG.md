# AI assistance log

This project used generative AI for code scaffolding, review, and documentation.
All model scores and descriptive statistics in the submitted work come from the
project's own data pipeline and saved outputs.

## Entry 1 — initial project scaffold

- Tool: Claude
- Scope: generated the initial shared Python modules, notebook structure,
  fake-data fixture, and README from the team's project plan.
- Human review: the team retained the building-level split, time-aware feature
  rules, model comparison design, and revised the generated code while running
  it on NYC Open Data.

## Entry 2 — completion audit (2026-12-01)

- Tool: OpenAI Codex
- Prompt summary: check the repository's remaining TODOs, complete non-slide
  work, and treat the slide deck as finished.
- Scope: replaced report-notebook placeholders with findings calculated by the
  existing pipeline, updated stale verification notes, aligned the fake-data
  schema with the verified facade columns, and documented the AI use.
- Human review required: confirm the group number, every team member's full
  name, and student IDs before submission.

## Entry 3 — integrate additions into main (2026-12-01)

- Tool: OpenAI Codex
- Prompt summary: use commit 37d97b6 as the base, supplement unfinished work,
  and designate the user's combined PowerPoint as the primary team deck.
- Scope: integrated report sections, download handling, model and diagnostic
  code, and results from a rebuild of the verified November 29 snapshot.
