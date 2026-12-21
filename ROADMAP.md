# Roadmap

## Phase 0 — Foundation (กำลังเริ่ม)
- [x] เก็บต้นฉบับเดิม
- [x] วางโครงสร้างโครงการ
- [x] ร่างสัญญาข้อมูลหลัก
- [ ] ตรวจทาน schema กับข้อมูลจริงใน Google Sheets

## Phase 1 — Baseline audit
- [ ] ตรวจทุกคอลัมน์ของ Dashboard, Fight_Program, Match_Log, Event_Master, Run_Log, Job_Queue, Error_Log, Creator_Feedback
- [ ] ตรวจ Apps Script uploader และ tool contracts ที่ใช้งานจริง
- [ ] แยกกฎที่ยืนยันแล้ว / กฎเก่า / กฎที่ต้องทดสอบ

## Phase 2 — Core pipeline
- [ ] Job manager และ persistent queue
- [ ] State transitions และ idempotency
- [ ] Retry / recovery / error taxonomy

## Phase 3 — Adaptive analysis
- [ ] Event detection
- [ ] Event scoring และ confidence calibration
- [ ] Clip boundary selection โดยไม่ล็อกความยาว
- [ ] Continuity และ duplicate slow-motion checks

## Phase 4 — Production & QC
- [ ] Rendering adapter
- [ ] Audio/video QC แยกกัน
- [ ] Metadata / checksum / upload verification

## Phase 5 — End-to-end validation
- [ ] ทดสอบกับวิดีโอจริงหลายลักษณะ
- [ ] Regression tests
- [ ] Pilot run ก่อนเปิดใช้งานอัตโนมัติ
