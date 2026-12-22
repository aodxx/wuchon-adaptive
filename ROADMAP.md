# Roadmap

## Phase 0 — Foundation
- [x] เก็บต้นฉบับเดิม
- [x] วางโครงสร้างโครงการ
- [x] ร่างสัญญาข้อมูลหลัก
- [ ] ตรวจทาน schema กับข้อมูลจริงใน Google Sheets

## Phase 1 — Baseline audit
- [ ] ตรวจทุกคอลัมน์ของ Dashboard, Fight_Program, Match_Log, Event_Master, Run_Log, Job_Queue, Error_Log, Creator_Feedback
- [ ] ตรวจ Apps Script uploader และ tool contracts ที่ใช้งานจริง
- [x] แยกกฎที่ยืนยันแล้ว / กฎเก่า / กฎที่ต้องทดสอบใน Skill

## Phase 2 — Run learning records
- [x] ร่าง run-manifest JSON Schema และ synthetic example
- [x] กำหนด manual post-production review และ Improvement Log
- [ ] บันทึก manifest จากงานจริงที่ได้รับอนุญาต
- [ ] ทดลองการบันทึกอัตโนมัติหลังยืนยัน connector/tool contracts

## Phase 3 — Adaptive analysis
- [x] กำหนด event-driven selection principles (guidance only)
- [ ] Event detection implementation
- [ ] Event scoring และ confidence calibration
- [ ] Clip boundary selection และ continuity/duplicate checks ผ่าน test footage

## Phase 4 — Production & QC
- [ ] Rendering adapter
- [ ] Audio/video QC implementation
- [ ] Metadata / checksum / upload verification
- [ ] Integration with authorized Drive/tracker tools

## Phase 5 — End-to-end validation
- [ ] ทดสอบกับวิดีโอจริงหลายลักษณะที่ได้รับอนุญาต
- [ ] Regression tests เทียบ baseline เดิม
- [ ] Pilot run แยกจากงาน production ที่กำลังดำเนินอยู่
- [ ] ขออนุมัติก่อนเปิดใช้งาน workflow ใหม่ใน production

สถานะ `[x]` หมายถึงเอกสารหรือ contract test มีอยู่ ไม่ได้แปลว่าระบบ end-to-end ผ่าน production test
