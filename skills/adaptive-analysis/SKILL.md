---
name: adaptive-analysis
status: draft
description: วิเคราะห์วิดีโอการแข่งขันเพื่อค้นหาเหตุการณ์และวางแผนเลือกช่วงคลิปตามบริบท โดยไม่ล็อกความยาว
---

# Adaptive Analysis — Draft

## หน้าที่
รับวิดีโอการแข่งขันที่ผ่านการระบุแหล่งที่มาและคู่แข่งขันแล้ว วิเคราะห์ timeline และส่งออก Event Timeline กับ Clip Plan ให้ระบบผลิตวิดีโอ

## ข้อบังคับ
- ห้ามกำหนดความยาวคลิปตายตัว
- ห้ามแต่งเหตุการณ์หรือ timestamp ที่ไม่มีหลักฐาน
- ทุก event ต้องอ้างอิง source timestamp
- แยก observation ออกจาก interpretation
- ระบุ confidence และเหตุผลของการเลือก
- รักษาบริบทก่อนและหลังเหตุการณ์สำคัญ
- หลีกเลี่ยงการตัดกลาง action
- ตรวจช่วง slow-motion ซ้ำกับเหตุการณ์ต้นฉบับ
- หากคุณภาพหลักฐานไม่พอ ให้ทำเครื่องหมาย NEEDS_REVIEW

## Output
1. Match identity reference
2. Event timeline
3. Candidate segments พร้อม start/end source timestamps
4. Event importance / confidence / rationale
5. Continuity warnings
6. Duplicate/slow-motion warnings
7. Human review items

## ยังไม่กำหนด
เกณฑ์คะแนน น้ำหนัก event taxonomy และกฎตัดต่อขั้นสุดท้าย ต้องปรับจากการทดสอบวิดีโอจริง
