---
name: wuchon-insight-highlight
description: Produce and review WUCHON INSIGHT bullfighting highlight videos using the Wuchon Adaptive, evidence-led workflow. Use when processing authorized match footage, selecting event-based highlights, assembling or quality-checking a video, or reviewing production outcomes for future improvement.
---
# WUCHON INSIGHT — Wuchon Adaptive Production Workflow

Use this skill to produce vertical match highlights for **WUCHON INSIGHT** — “เห็นทุกจังหวะ เข้าใจทุกเกม”. Let evidence from each match determine the story, selected moments, replay use, and final duration. Preserve verified brand and quality standards, but do not assume a fixed number of chapters, a fixed runtime, or a fixed replay count.

## 1. Status labels and production continuity

Label instructions and capabilities accurately:

- **Implemented** — documented or available in this repository; this does not by itself mean production-tested.
- **Tested** — exercised against an identified, authorized test asset with recorded results.
- **Proposed** — a design or workflow idea not yet implemented or validated.
- **Not Available / Not Verified** — absent from the current session or not confirmed for the current account/session.

Do not stop, cancel, or hold an active production task to develop Wuchon Adaptive. Keep using the currently approved production workflow for active work. A new instruction, schema, or tool is not production-ready merely because it is documented. Introduce a change to live production only after a safe test with authorized footage, recorded results, and explicit approval. If a new capability fails or is unavailable, fall back to the known working procedure without changing source permissions.

## 2. Tool availability: inspect this session before use

The following were present in one development session and are not guarantees for every session:

- **Verified in the inspected development session:** `ffmpeg`, `ffprobe`, `manus-analyze-video`, and the Manus `generate_speech` MCP tool were available. The speech tool accepts `voice_name`, `language_code`, ordered `turns`, and a `.wav` output path. Read the current TTS skill and tool schema before choosing a voice; do not assume a voice such as `Puck` is supported.
- **Connector-dependent / not verified:** `gws` and `rclone` executables were present, but Drive account connection, scopes, access to a target folder, and read/write permissions were not verified. Follow the current Google Workspace integration instructions and inspect the live CLI/tool help before use.
- **Not available in that inspected shell:** commands named `execute_bash`, `view_file`, and `text_to_speech` were not found. Do not invoke them as shell commands. Use actual `exec`, file/image viewing, and MCP interfaces available in the current session.
- **Not verified:** named Drive MCP operations such as `drive:download_file_content`, `drive:create_file`, Apps Script resumable upload, tracker tabs, and tracker columns. Treat them as unavailable until the current connector exposes and confirms them.

This status is session-specific. Re-check current tool schemas and permissions at the start of each task; do not copy credentials or access tokens into command output, manifests, or logs.

## 3. Discover source footage safely

1. Search only locations available through the user-authorized Drive connection or assets explicitly supplied by the user. Confirm that the selected file is the intended match and that the session has read permission.
2. Never change a file or folder to `anyoneWithLink` or otherwise grant public access to work around a download limit. Do not broaden sharing automatically. If authorized access is unavailable, stop that download attempt and ask the user to connect the right account, grant the narrowest necessary private permission, or provide the file through an approved route.
3. Do not delete, move, or overwrite source footage. Work on a local copy in a task-specific temporary/intermediate directory and clean it up only after the output is verified and the user’s retention requirements are satisfied.
4. Use logos only when found among user-provided or authorized brand assets. Confirm the correct logo variant and transparency before compositing; do not infer that numeric file names or Drive IDs are valid without checking.
5. Record source filename and a non-secret file reference in the run manifest. Avoid recording personal data or credentials.

## 4. Inspect and build an evidence timeline

1. Check available tools, source integrity, video dimensions, frame rate, duration, audio streams, and rotation metadata with `ffprobe` when available. Report missing streams or unreadable media rather than silently assuming them.
2. Inspect representative frames/contact sheets and sample more densely around fast action. Use video analysis or audio/transcription capabilities only if present in the current session. Clearly distinguish direct visual/audio observations from interpretation.
3. Treat on-screen match banners as a source for displayed names, corner assignments, and prize details, but cross-check against other evidence. Record discrepancies rather than silently choosing one source. Verify winner/time from reliable source evidence before presenting them as facts.
4. Create an event timeline in original-source timestamps. For each candidate event, record type, start/end, evidence, confidence, and importance. Mark unsupported claims `NEEDS_REVIEW`; do not invent events, odds, bull histories, identities, results, or timestamps.
5. Note unusable ranges such as freezes, waiting screens, black borders, corrupted overlays, or signal loss. Keep the original source position and explain any exclusion.
6. Analyze the match as a whole before choosing clip boundaries. Include enough lead-in and aftermath to preserve the action and its meaning; avoid cutting mid-action. Verify left/right positions in the actual frame before close crops or replays.

## 5. Choose an adaptive story and edit plan

Build the sequence from the evidence and narrative of this particular match. There is no required chapter count, section order, runtime, or number of replays. A short decisive match may need only context, decisive action, result, and concise close; a longer match may support history, momentum shifts, odds changes, exchanges, and multiple evidence-backed replays. Include or omit any element based on available evidence and viewer comprehension.

For every selected interval, record source start/end timestamps, why it matters, confidence, and its role in the story. Record rejected or skipped candidate intervals and reasons when they were considered. Avoid duplicate coverage unless a replay materially improves understanding. Preserve chronological clarity or make any intentional non-linear order obvious. Let the actual events determine the final duration; do not pad to a target or force a chapter template.

### Brand standards to preserve when suitable

These are established design constraints from the supplied production brief; verify asset availability and test rendering in the current environment before relying on exact implementation details:

- Vertical `9:16`; the established target is `720x1280` at `30 fps` where source/rendering support it.
- WUCHON INSIGHT identity and tagline: `WUCHON INSIGHT • เห็นทุกจังหวะ เข้าใจทุกเกม`.
- Established palette: dark navy `#080C18`, gold `#FFC400`, red `#E63946`, blue `#2F6BFF`, and orange to distinguish live stadium footage.
- A readable top scoreboard may show pair/prize, red/blue sides, `VS`, venue, and date only when verified. A match-map/timeline HUD may show source-time position and evidence-backed events.
- Winner styling must match the verified winning corner. If winner evidence is unclear, do not show an unverified winner badge.
- Prefer unobtrusive white corner brackets and a restrained `[ANALYZE]` treatment for analysis replays; avoid decorative floating arrows/circles that obscure the action.
- Avoid fast-forward above `2.0x`; use slower playback or freeze/replay only when it helps viewers understand an evidenced action and the result remains smooth.
- Do not use the prohibited phrase `ผลวัวชนวันนี้` in branded output.
- Keep text legible and Thai copy natural. Spell numbers in spoken narration when required by the selected voice/tool and audience; keep on-screen numerals readable unless the brief specifically requires words.

These visual values are reference defaults, not proof that fonts, logos, filters, or exact crop values are installed/tested. Check font availability, source geometry, output crop, and actual rendered frames before delivery.

## 6. Audio, rendering, and quality checks

1. Preserve authentic stadium sound where useful and legally/technically available. Duck or mix narration so announcer/crowd cues remain intelligible. Do not promise an “uncut” live section or fixed duration unless the selected source interval and final render actually satisfy it.
2. Generate Thai narration only when the story needs it and a speech tool is available. Use the live tool schema and approved voice catalog; spell out spoken numbers where required. Keep narration factual, supported by the timeline, and aligned to the visible event.
3. Use FFmpeg filters and encoding settings as candidates to test, not universal fixed recipes. Check loudness, clipping, channel layout, sync, and intelligibility on the rendered output. Do not claim exact LUFS/peak compliance without measuring it.
4. Before upload, inspect the rendered video and audio using available tools. Verify narrative coverage, source-time references, crop, overlays, winner color, text, freeze/signal issues, audio sync, codecs, dimensions, frame rate, duration, and file playability. Record pass/fail/needs-review for each applicable check.
5. Upload only through an authorized connector and destination. Verify the uploaded object by its returned identifier and compare known size/checksum when available. Do not assume an upload or tracker write succeeded from a command that merely started.
6. Keep temporary inputs until output and destination verification succeed. Do not remove user source files.

## 7. Per-run manifest and post-production learning

Create one `run-manifest.json` per production attempt from `schemas/run-manifest.schema.json`. Use `examples/run-manifest.example.json` only as a synthetic illustration, never as a record of a real production. Record source metadata, analyzed events, timestamps, evidence/confidence, selected and rejected intervals with reasons, narrative order, edit/audio actions, QA, output details, upload status, issues, and next-run recommendations. Never include credentials, passwords, access tokens, or secret-bearing URLs.

After production, complete the eight review questions in the manifest and append a concise entry to `docs/improvement-log.md` (or the approved project copy): event coverage, missed key moments, redundancy, story flow, duration fit, audio quality, match fact accuracy, and recurrence prevention. Separate one-off incidents from repeated patterns. Do not change a general production rule based on a single match; require evidence from multiple independent runs and a test before proposing a general rule change. A log entry is a learning record, not automatic self-modification.

## 8. Current implementation boundary

The repository currently contains this workflow guidance, JSON schemas, and documentation; it does not implement an automated Drive downloader, video event detector, renderer, uploader, tracker writer, or automatic learning loop. A manifest schema/example and manual review log are documentation/data-contract artifacts, not an end-to-end production system. Production activation remains **Not Tested** until authorized footage is processed in an isolated test and results are recorded. Keep the established workflow as the fallback until that evidence exists and the user approves a change.
