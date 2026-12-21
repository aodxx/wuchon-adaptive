---
name: wuchon-end-to-end-pipeline
description: 'Autonomous end-to-end WUCHON INSIGHT bullfighting (wuachon) production pipeline with two tracks: (1) Scheduled/Evening VOD batch across all stadiums for the current date (finished livestreams >= 30 min post-end), and (2) On-Demand Live-DVR extraction when the user supplies an active livestream URL. Includes explicit Tool Interface Contracts (I/O schema & error handling), standardized State Machine (DISCOVERED to LOGGED + FAILED/RETRY/SKIPPED), Confidence Engine, Recovery Engine, Pre-Upload Quality Control (QC) Gate, Wan Phra no-fight rule, anti-rerun checks, 9:16 Adaptive v4 editing with announcer bull histories, Apps Script resumable upload (~22 MB full master + <7 MB fallback), MD5/size verification, and Master Production Tracker logging (including Job_Queue and Error_Log).'
---
# WUCHON INSIGHT End-to-End Pipeline (v4 Architecture)

Fully autonomous workflow from verified schedule lookup and YouTube match discovery (or Live-DVR capture) to finished 9:16 Adaptive v4 highlight upload in Google Drive and mandatory progress logging in the central Google Sheet — governed by explicit **Tool Contracts**, a **Standardized State Machine**, a **Confidence Engine**, a **Recovery Engine**, and a **Pre-Upload Quality Control (QC) Gate**.

## Central Tracking Sheet (Mandatory)

- **Master Production Tracker (`spreadsheet_id`):** `1Rm3zGkspiyrEugi4f_vjGxz8O6flTpOuoEaTVBXo0rU` (`WUCHON INSIGHT - Master Production Tracker` in root Drive folder `วัวชน` `1aZcQli3sjRPrBqNOPLQPKOa504x383eS`).
- **Tabs (8 total):** `Dashboard`, `Fight_Program`, `Match_Log`, `Event_Master`, `Run_Log`, `Job_Queue`, `Error_Log`, `Creator_Feedback`.

## Verified Fight Schedule Sources (Anti-Rerun Whitelist)

1. `https://xn--42cm9bc8cna1fc.com/program/` and `https://xn--42cm9bc8cna1fc.com/calendar/` (คลับวัวชน — separates วันเปรียบ vs วันชน and marks วันพระ งดชน)
2. `https://wuachon.co/category/%E0%B9%82%E0%B8%9B%E0%B8%A3%E0%B9%81%E0%B8%81%E0%B8%A3%E0%B8%A1%E0%B8%A7%E0%B8%B1%E0%B8%A7%E0%B8%8A%E0%B8%99/` (วัวชนออนไลน์)
3. `https://bullfighting.bet/%E0%B9%82%E0%B8%9B%E0%B8%A3%E0%B9%81%E0%B8%81%E0%B8%A3%E0%B8%A1%E0%B8%A7%E0%B8%B1%E0%B8%A7%E0%B8%8A%E0%B8%99/` (Bullfighting.bet)
4. `https://wuachonwin.com/category/%E0%B8%A7%E0%B8%B1%E0%B8%A7%E0%B8%8A%E0%B8%99/%E0%B9%82%E0%B8%9B%E0%B8%A3%E0%B9%81%E0%B8%81%E0%B8%A3%E0%B8%A1%E0%B8%A7%E0%B8%B1%E0%B8%A7%E0%B8%8A%E0%B8%99/` (Wuachonwin)

---

## Tool Interface Contracts (Schema, I/O & Error Handling)

| Tool / Endpoint | Key Inputs | Expected Output | Failure Modes & Handling |
| :--- | :--- | :--- | :--- |
| `youtube_mcp:search` | `query` (string) | Video list (`videoId`, `title`, `channel`, `duration`, `liveStatus`) | Empty/timeout → retry 2x with alternate keywords (`ถ่ายทอดสดวัวชน`, `วัวชน`), else log `YOUTUBE_URL_INVALID` (`Severity=WARN`). |
| `youtube_mcp:get_video_details` | `video_id` / `url` | `title`, `durationMs`, `publishDate`, `description`, `chapters` | Unavailable/private/deleted → log `YOUTUBE_URL_INVALID` (`Retryable=NO`), set match/event `SKIPPED`. |
| `youtube_mcp:get_video_transcript` | `video_id`, optional chunk window (`3600000` ms) | Timestamped transcript text | Missing/disabled → log `TRANSCRIPT_MISSING` (`Severity=WARN`, `Retryable=NO`), fall back to audio chunk inspection via `view_file`. |
| `text_to_speech:generate_speech` | `script` (plain Thai, numbers in words), `language_code="th-TH"`, `voice="Puck"`, `file_name` | `{status: "SUCCESS", file_name, duration_seconds}` | Error or duration exceeds shot window (`>1.25x` speedup needed) → tighten script & regenerate (max 3x); persistent fail → log `TTS_FAILED`, set `RETRY`. |
| `drive:search_files` | `query` (structured: `title contains`, `parentId =`, `mimeType =`) | `{files: [{id, title, mimeType, parentId, viewUrl}]}` | Empty → proceed to create folder; API error → backoff retry (`5s/15s/30s`). |
| `drive:create_file` | `title`, `mime_type`, `parent_id`, `base64_content` (`file://` URI), `text_content` (`""` for folders) | `{id, title, fileSize, viewUrl}` | HTTP `413` (> ~7.3 MB) → **expected** for 22 MB masters; always use Apps Script Resumable Upload instead (only `< 7.0 MB` fallback uses `drive:create_file`). |
| **Apps Script Resumable Uploader** (Web App `/exec`) | JSON POST `{action, secret, ...}` (`ping`, `init`, `chunk`, `query`, `find`, `verify`); `secret` from env/prompt, **never hardcoded** | `init`→`uploadUrl`; `chunk`→`308 partial` / `200 complete`; `query`→`range`; `find`→`files[]`; `verify`→`{id, size, md5Checksum, mimeType, trashed, videoMediaMetadata}` | `403 unauthorized/insufficient scopes` → **do NOT retry**, log `AUTH_SCOPE_ERROR` (`CRITICAL`), set `FAILED`. `404/410` → run `find` first before `init`. `429/5xx`/HTML timeout → log `DRIVE_UPLOAD_FAILED` (`Retryable=YES`), run `query` and resume from `last_confirmed_byte + 1`. |
| `sheets_agent:call` | `spreadsheet_id`, `instructions` (`<sheet_task_payload>` XML), `summarized_plan` | `{response, spreadsheet_url}` | Timeout/API error → log `SHEET_API_ERROR` when available, keep checkpoint at `UPLOADED` (`Job_Status=RETRY_WAIT`) — **never** re-render or re-upload. |
| `drive:read_file_content` | `file_id` | Full text/table representation of Sheet | Read-back confirmation gate after `sheets_agent:call` before setting `LOGGED`. |

---

## Priority 1: Standardized State Machine

Every match job moves **forward only** through these canonical states (mirrored in both local `tx_state/<safe_match_key>.state.json` and `Job_Queue.Current_Stage`):

```
DISCOVERED → VERIFIED → EXTRACTED → ANALYZED → RENDERED → QA_PASSED → UPLOADED → LOGGED
```

Control / terminal states:
- **`RETRY`:** Transient failure eligible for backoff retry (`Attempts < Max_Attempts`, default `5`). Mirrored to `Job_Queue.Job_Status = RETRY_WAIT`.
- **`FAILED`:** Non-retryable failure (e.g., `AUTH_SCOPE_ERROR`, `HASH_MISMATCH` after quarantine, or `Attempts >= Max_Attempts`). Preserves all local files for inspection and writes root cause to `Error_Log`.
- **`SKIPPED`:** Intentionally excluded (Wan Phra no-fight day, rerun stream, duplicate already `LOGGED` in Drive/`Match_Log`, or Confidence Engine score `< 60`).

*(Note: After `LOGGED` is confirmed by read-back, intermediate `*_raw.mp4` clips may be deleted and the local checkpoint marked cleaned.)*

---

## Priority 2: Confidence Engine (Pre-Production Gate)

Before transitioning a match from `DISCOVERED` to `VERIFIED`, compute a **Confidence Score (0–100)** from 4 independent signals:

| Signal | Weight | Full Points | Partial Points | Zero Points |
| :--- | :---: | :--- | :--- | :--- |
| **1. Stadium Name** (normalized core name) | **25** | Exact match across `Fight_Program` + stream title/banner | Fuzzy match / alias variant (e.g., `นานาชาติ` vs `สนามกีฬาชนโคนานาชาติ`) | Unmatched stadium |
| **2. Fight Date** | **25** | Not Wan Phra + stream date matches `Fight_Program` date (`+0` rerun flags) | Date inferred from upload timestamp only (within 24h) | Wan Phra or title shows past date |
| **3. Pair Number** | **20** | Banner pair # matches `Fight_Program` (or shifted cleanly by +/-1 card order) | Missing banner pair #, matched by sequence only | Conflicting pair card with no match |
| **4. Bull Names & Nicknames** | **30** | Both Red & Blue core names/nicknames match banner + `Fight_Program`/audio | 1 bull matches exactly + 1 inferred from announcer audio | Neither bull matches today's program |

**Decision Thresholds:**
- **`85–100` (`HIGH`):** Proceed automatically to `VERIFIED → EXTRACTED`.
- **`60–84` (`MEDIUM`):** Allowed to proceed **only** after cross-checking on-screen banner + announcer audio; record exact ambiguity in `Match_Log.Notes` (e.g., banner pair shift `ป้ายช่วงบ่ายแสดงคู่ที่ 5`).
- **`< 60` (`LOW`):** **Block production** — mark `SKIPPED` (likely rerun or mismatched stream), log reason to `Event_Master` / `Match_Log`, and alert the user.

---

## Priority 3: Recovery Engine (Resume From Last Verified State)

On every run (scheduled or manual), **before** starting new discovery, load local `tx_state/*.state.json` and read `Job_Queue` (`Job_Status IN ('QUEUED','RETRY_WAIT','RUNNING')`). Resume each incomplete job strictly from the step **immediately after** its last verified state:

| Last Verified State | Exact Resume Action | Must NOT Repeat |
| :--- | :--- | :--- |
| `DISCOVERED` | Run Confidence Engine & anti-rerun check → `VERIFIED` | YouTube search |
| `VERIFIED` | Download/trim `*_raw.mp4` & create Drive subfolder → `EXTRACTED` | Schedule verification |
| `EXTRACTED` | Audit frames/banner/audio chunks, lock timestamps & generate TTS → `ANALYZED` | Stream download/trim |
| `ANALYZED` | Render 9:16 Adaptive v4 master MP4 (~22 MB) → `RENDERED` | Audio audit / TTS |
| `RENDERED` | Run Pre-Upload QC Gate (Priority 4) → `QA_PASSED` | FFmpeg render |
| `QA_PASSED` | Run `find` → `query` existing `upload_url` → send remaining `4 MiB` chunks → `verify` (`size`+`md5`) → `UPLOADED` | Re-render or restart from byte 0 |
| `UPLOADED` | Upsert `Match_Log`, `Job_Queue`, `Event_Master`, `Fight_Program`, `Error_Log`, `Run_Log` + read-back check → `LOGGED` | Re-render or re-upload |
| `LOGGED` | Safe Deletion Gate passed → delete large `*_raw.mp4` | Anything |

**Idempotent Retry Backoff:** For transient errors (`timeout`, `429`, `5xx`, HTML error page from Apps Script), retry up to 5 times (`5s → 15s → 30s → 60s → 120s` with jitter), updating `Attempts`, `Next_Retry_At`, and `Last_Error_ID` in `Job_Queue`. When a retried job later succeeds, update its `Error_Log.Resolution_Status` to `AUTO_RECOVERED`.

---

## Priority 4: Quality Control (Pre-Upload QC Gate)

A clip **cannot** move from `RENDERED` to `QA_PASSED` (and **cannot** be uploaded) until **all 4 pillars** pass:

1. **Video Integrity:**
   - `ffprobe`: `width=720`, `height=1280`, `30 fps`, rotation metadata empty/`0`, H.264 `yuv420p`.
   - Visually inspect `qa_grid.jpg` via `view_file`: no overlapping text, no raw `[RED]`/`[BLUE]` tags (only `[ANALYZE]` parses into a pill badge), clean logos, `s4_circle=None`, `s6_circle=None`, fast-forward `<= 2.0x`, `1.4x` zoom + `0.5x` slow-mo on key moments.
2. **Audio Quality:**
   - AAC stereo `48 kHz`, loudness normalized (`-16 LUFS`), no dead-air gap `>= 12.0s`.
   - No TTS segment cut off or sped up `> 1.25x`; all numbers, prizes, and times spoken clearly in Thai words.
3. **Match Data Accuracy:**
   - On-screen banner is authoritative for corner colors/pair shifts; announcer audio history (owners, prior records, odds) is accurately reflected in script and cards.
   - Never use the phrase `ผลวัวชนวันนี้`.
4. **File Integrity (Pre- & Post-Upload):**
   - Pre-upload: compute and store `size_bytes`, `md5` (32-char hex), and `sha256` (64-char hex) in `tx_state`. Confirm `ffprobe` decodes duration/streams cleanly with valid MP4 container (`ftyp` header).
   - Post-upload: call Apps Script `verify` and confirm `trashed == false`, `int(drive.size) == local.size_bytes`, `drive.md5Checksum == local.md5`, `mimeType == "video/mp4"`, and playable metadata (`videoMediaMetadata`).
   - **Safe Deletion Gate:** Delete `*_raw.mp4` **only after** `QA_PASSED` + `UPLOADED` (verified) + `LOGGED` (Sheet read-back confirmed).

---

## Core Production Rules (Quick Reference)

- **Wan Phra Gate:** Zero fights on Wan Phra (`วันพระ`). Skip all streams dated on Wan Phra as `RERUN_SKIPPED` and log `WAN_PHRA_NO_FIGHT`.
- **Two-Track Model:** Track 1 (Evening VOD batch, finished `>= 30 min`, `>= 30 min` duration, multi-part streams supported); Track 2 (On-Demand Live-DVR when user supplies an active live URL).
- **Deduplication:** `Date + Normalized Core Stadium Name + Pair Number`. Multiple stadiums per day allowed; never duplicate the same stadium folder on the same date.
- **yt-dlp Flags:** `--no-check-certificates --js-runtimes node:/usr/bin/node --user-agent "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)" -f "135+140/best[height<=480]"`.
- **Drive Full-Quality Upload:** Primary = Apps Script Resumable Upload in `4 MiB` (`4,194,304` byte) chunks (`~22 MB` full master). Fallback = 2-pass `< 7.0 MB` (`375k/80k`) via `drive:create_file`. **Never** hardcode Web App secrets in skill files or `.zip` archives.
- **Batch Timeout Safety:** Process one match render at a time (or monitor background FFmpeg PIDs) to avoid 10-minute bash timeouts.
