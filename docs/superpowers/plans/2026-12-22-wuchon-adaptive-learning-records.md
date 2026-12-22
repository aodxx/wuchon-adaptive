# Wuchon Adaptive Learning Records Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Update the WUCHON INSIGHT skill toward event-driven Wuchon Adaptive and introduce a validated per-run manifest and learning log without changing live production behavior.

**Architecture:** Keep the Skill as operating guidance with explicit tool-availability states and safe Drive access. Represent each production attempt as a strict JSON manifest validated by a JSON Schema, with an illustrative non-production example and a separate append-only improvement log. Update project status and changelog to distinguish implemented artifacts from untested production integration.

**Tech Stack:** Markdown, JSON Schema Draft 2020-12, Python unittest, `jsonschema` for schema validation.

**Spec:** User-approved instructions in `pasted_content.txt` (current task attachment).

## Global Constraints

- Do not stop or alter any in-progress production work.
- Do not switch live Production Workflow until tests support it and the user approves that transition.
- Do not edit `legacy/`.
- Never grant public Drive access automatically; use only authorized existing permissions.
- Do not record credentials, passwords, or tokens in manifests or logs.
- Mark illustrative data as synthetic and never represent it as actual production evidence.

---

### Task 1: Update the production Skill

**Files:** Modify `skills/wuchon-insight-highlight/SKILL.md`.

- [x] Replace Adaptive v4 naming with Wuchon Adaptive.
- [x] Retain useful brand/QA standards while making narrative chapters, duration, and replay count event-driven.
- [x] Separate verified tools, connector-dependent tools, proposed procedures, and unavailable capabilities.
- [x] Keep the current production route as fallback until isolated tests pass.
- [x] Document authorized Drive access and safe failure behavior.

### Task 2: Define manifest and example

**Files:** Create `schemas/run-manifest.schema.json`, `examples/run-manifest.example.json`.

- [x] Define source metadata, event evidence/timestamps/confidence, selected and rejected intervals, story order, edits, QA, output/upload state, issues, and recommendations.
- [x] Use strict object shapes and exclude credentials/tokens/password fields.
- [x] Mark sample values as synthetic; include no real user, account, match, or file identifiers.

### Task 3: Add the learning log and validation tests

**Files:** Create `docs/improvement-log.md`, `tests/test_run_manifest_schema.py`, `tests/requirements.txt`.

- [x] Specify a per-run post-production review and the eight required learning questions.
- [x] Separate one-off incident notes from repeated patterns; require evidence before changing general production rules.
- [x] Validate the schema itself, the example manifest, and rejection of malformed data and forbidden credential fields.

### Task 4: Update project status and release notes

**Files:** Modify `CHANGELOG.md`, `docs/implementation-status.md`, `ROADMAP.md`, `tests/README.md`.

- [x] Record implemented artifacts and real test results.
- [x] Mark production execution, Drive integration, automatic logging, and quality improvements as untested/proposed where appropriate.
- [x] Preserve legacy files unchanged.

### Task 5: Verify and report

**Files:** All changed files above.

- [x] Run Python unit tests and JSON Schema Draft 2020-12 validation.
- [x] Run JSON parsing and `git diff --check`.
- [x] Confirm the legacy file is unchanged and no credential-like values are present in the example.
- [x] Report changes, actual test results, untested capabilities, and next-phase proposals; do not claim production activation.
