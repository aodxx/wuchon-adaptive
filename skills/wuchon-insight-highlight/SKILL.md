---
name: wuchon-insight-highlight
description: Create vertical 9:16 tactical bullfighting (wuachon) highlight videos for the WUCHON INSIGHT brand from Google Drive match folders using the Flexible Rich-Detail (Adaptive v4) format. Use when the user asks to process, edit, summarize, or create WUCHON INSIGHT highlight videos from the Drive "วัวชน" folder, or asks to pick up unfinished bullfighting clips and save the finished highlight back into the same Drive folder.
---
# WUCHON INSIGHT Highlight Video Workflow (Flexible Rich-Detail / Adaptive v4)

Standard production workflow for vertical 9:16 bullfighting highlight videos for **WUCHON INSIGHT** ("เห็นทุกจังหวะ เข้าใจทุกเกม"). Uses a **Flexible Story-Driven Duration** (no fixed 2-minute cap) with rich announcer history, live odds progression, uncut stadium `LIVE CLASH` audio, dynamic match-map HUD, and full QA verification.

## Step 1: Discover & Download Match Videos from Drive

> **Access safeguard:** Use the user-authorized Drive connection and existing permissions. Do not change a file or folder to `anyoneWithLink` automatically; if access changes are necessary, request explicit authorization and prefer the narrowest access scope.

1. Search Google Drive `วัวชน` (`1aZcQli3sjRPrBqNOPLQPKOa504x383eS`) for match subfolders (`<date_stadium>/<pair_subfolder>/`).
2. **Large-File Download (>10 MB Bypass):** Do NOT rely on `drive:download_file_content` (10 MB cap). Ensure `anyoneWithLink` permission if needed, then stream in `execute_bash` via Python `urllib.request` or `curl` from `https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download` (parsing `uuid`/`confirm` if prompted) into `artifacts/file_generation/ttl=63d/intermediate/<name>_raw.mp4`.
3. Locate brand logos `1385.png` (stacked) and `1388.png` (horizontal) in `user_uploaded_files/` or Drive `1hJptQdA73VMZ5EDXIFLrKbAxcfgWVH5S`. Key out dark logo backgrounds to alpha cleanly.

## Step 2: Mandatory Pre-Creation Audio, Banner & Visual Audit

1. Run `ffprobe` for exact `width`, `height`, `r_frame_rate`, and `duration`.
2. Extract `overview_4x4.jpg` (contact sheet), full-res lower-third banner frames (`f_banner_30/mid/end.jpg`), and dense action strips around key exchanges/finishes.
3. **Full Announcer Audio Audit:** Split raw audio into MP3 chunks (`~360–420s` each for long matches) and listen via `view_file` to capture authentic:
   - Bull histories, owners/villages/camps, coat colors, prior win/loss records, and fighting styles.
   - Live betting odds progression (`ราคาเปิด → ราคาพลิก → ราคาไหล`).
   - Authentic stadium callouts/terms (e.g., `ได้ไม้เดียว`) and official winner/time.
4. **Banner Priority:** Treat the raw video's on-screen banner as authoritative for bull names, nicknames, corner assignments, and prize amounts (note any announcer discrepancy in `Notes`).
5. **Clean Banner-Free Crop & Signal-Aware Selection:**
   - Crop broadcast overlays cleanly (e.g., `crop=854:320:0:82,scale=720:404:force_original_aspect_ratio=increase,crop=720:404`, adjusting if source geometry differs).
   - Avoid frozen, waiting (`รอสัญญาณสักครู่..`), black-border, or banner-glitch frames. If broadcast signal hiccups affect part of the match, disclose it transparently on the Summary card.
   - Lock exact chronological timestamps and verify Left vs Right bull positions on screen for zoomed analysis shots.

## Step 3: Flexible Rich-Detail Structure & Locked HUD Invariants

**Flexible Story-Driven Duration (No Fixed 2-Min Cap):** Let the actual match narrative and announcer detail determine total runtime (e.g., `~1:55` for a quick 5-min KO closing match, `~2:25–3:00+` for dramatic long matches with odds swings and rich exchanges).

**Approved Chapter Structure:**
1. **Hook (`~8–10s`):** Zoomed climax/chase shot, bold headline + stakes.
2. **Intro (`~5–7s`):** Stacked logo, match badge, full Red vs Blue names + owners/profiles, venue/date, prize & headline.
3. **01 History & Opening Odds:** Owners, hometowns, fighting styles, prior records, opening odds badge.
4. **02 Opening Clash / Pre-Fight Setup:** Early exchange or closing-match setup with odds badge.
5. **03 Slow-Mo #1 (`AI ANALYSIS`):** Key turning point or odds flip (`1.4x` zoom, `0.5x` repeat-frame slow-mo, white corner brackets, `[ANALYZE]` pill).
6. **04 Mid-Fight Pressure & Odds:** Long-game momentum & odds movement badge *(omit for quick 2–5 min KO matches)*.
7. **`LIVE CLASH` (`20–24s` uncut authentic stadium audio):** Orange border & live pill, `1.0x` real speed; mix authentic crowd/announcer audio with `highpass=120, lowpass=7500, loudnorm=I=-15, 0.8s fade in/out`.
8. **Slow-Mo #2 (`AI ANALYSIS`):** Decisive strike/chase replay (`1.4x` zoom, `0.5x` slow-mo, white corner brackets, `[ANALYZE]` pill).
9. **Winner Card:** Pill badge colored to match the **winning corner** (`RED` if Red wins, `BLUE` if Blue wins) + official time & prize.
10. **Summary Card:** 3 concise takeaways + gold box for either **ศัพท์วันนี้ (จากเสียงโฆษกสนาม)** or **หมายเหตุคุณภาพสัญญาณไลฟ์** when broadcast hiccups occurred.
11. **Outro:** Stacked logo, tagline, next-match CTA.

**Locked Visual & Branding Invariants:**
- **Canvas:** `720x1280`, `30 fps`, no rotation metadata, `NotoSansThai-Bold` + `DejaVuSans-Bold`, blurred `#080C18` background, Gold `#FFC400`, Red `#E63946`, Blue `#2F6BFF`, Orange for `LIVE CLASH`.
- **Top Scoreboard HUD:** `คู่ที่ X • รางวัล X`, Red/Blue corner boxes with nicknames & status (e.g., `(รอง)`/`(ต่อ)`), `VS` gold circle, venue + date.
- **Dynamic Match Map (`แผนที่เกม`):** Progress bar with white event dots + cyan/gold live marker + real-time raw match clock (`MM:SS`).
- **Bottom Footer:** Progress bar + tagline `WUCHON INSIGHT • เห็นทุกจังหวะ เข้าใจทุกเกม`.
- **No Floating Circles or Arrows:** Use white corner brackets and clean `[ANALYZE]` pill (no distracting floating circles/arrows).
- **Smooth Speed:** Cap fast-forward at `<= 2.0x` (never choppy `6.0x`).
- **Locked Branding Rule:** Never use the phrase `ผลวัวชนวันนี้`.

## Step 4: Natural Thai Voiceover & Strict 1:1 AV Sync

1. Generate Thai TTS segments via `text_to_speech:generate_speech` (`voice="Puck"`, `language_code="th-TH"`).
2. Spell out all numbers, prizes, odds, and timestamps in Thai words.
3. Trim only leading/trailing silence (`silenceremove`) to preserve natural internal pauses; keep each narration segment inside its shot window so voiceover matches what is literally on screen.
4. Normalize final mixed audio (`loudnorm=I=-16:TP=-1.5:LRA=7`, `48kHz` stereo AAC).

## Step 5: Dual-Option Render, QA Gate, Upload & Cleanup

1. **Primary Master:** Render full master at `~22.0 MB` (`H.264 yuv420p`, `AAC 48kHz stereo`) in `artifacts/file_generation/ttl=63d/output/` for Apps Script resumable upload.
2. **Direct-Upload Fallback (`< 7.0 MB`):** Also encode a 2-pass copy targeting `6.75 MB` (`a_kbps=64`, dynamic `v_kbps` by duration) when uploading directly via `drive:create_file`.
3. **Mandatory QA Gate:** Visually inspect `qa_grid.jpg` via `view_file` (verify overlays, corner colors, winner badge color, clean crop, no glitches) and confirm audio sync before uploading.
4. **Upload Verification & Logging:** Verify Drive `fileSize` matches local file byte-for-byte. Update the central Master Production Tracker (`Match_Log`, `Event_Master`, `Run_Log`) and read back to confirm.
5. **Cleanup:** Remove large temporary raw/cropped MP4s only after Drive upload verification and Tracker logging succeed.
