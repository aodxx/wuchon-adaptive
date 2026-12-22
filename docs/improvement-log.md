# Wuchon Adaptive Improvement Log

This log records production-learning candidates; it does **not** change production rules automatically. Keep one entry per evidence-backed review and reference the corresponding run manifest by a non-secret run ID.

## Status and evidence rules

- **Implemented:** the log format and manual review procedure exist in this repository.
- **Tested:** only an entry with concrete evidence from an authorized test or production run can be marked tested.
- **Proposed:** an improvement is a candidate until reproduced and tested outside live production.
- **Not Available:** automatic ingestion of run results, trend analysis, and rule updates are not implemented.

Classify every observation as `RUN_SPECIFIC` or `REPEATED_CANDIDATE`. A single match can justify a one-run correction or a test idea; it cannot justify changing a general production rule. Treat an issue as a repeated candidate only after evidence from at least two independent runs and note any confounding differences. Validate proposed changes on authorized test footage, compare against the established workflow, record outcomes, and obtain approval before changing production behavior.

Do not include credentials, passwords, tokens, private share URLs, or unnecessary personal data. Do not copy raw audio/video into this log. The run manifest is the evidence pointer; the log is a concise synthesis.

## Required post-production questions

For each run, answer in the manifest:

1. Were the important events selected comprehensively?
2. Were important events missed?
3. Were any selected intervals redundant?
4. Was the event order understandable?
5. Did the final duration fit the actual match story?
6. Were stadium sound and narration complete and intelligible?
7. Were bull names, owners, and match result accurate and evidence-backed?
8. What error should not recur, and is it run-specific or supported as a repeated pattern?

Use `NEEDS_REVIEW` where evidence is incomplete instead of guessing.

## Entry template

```markdown
### YYYY-MM-DD — <short neutral issue title>

- Status: PROPOSED | TESTED | ACCEPTED_FOR_FUTURE_TEST | REJECTED
- Scope: RUN_SPECIFIC | REPEATED_CANDIDATE
- Run manifest refs: <non-secret run IDs>
- Observation: <what happened, without speculation>
- Evidence: <timestamps/check IDs/results>
- Impact: <effect on selection, continuity, facts, image, sound, or delivery>
- Candidate adjustment: <smallest testable change; do not declare it a production rule>
- Test plan/result: <test asset, comparison, pass/fail, remaining risks>
- Production approval: NOT_REQUESTED | PENDING | APPROVED | DECLINED
```

## Entries

No real production findings have been recorded yet. The sample manifest under `examples/` is synthetic and must not be cited as production evidence.
