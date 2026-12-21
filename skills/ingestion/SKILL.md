---
name: ingestion
status: draft
description: รับวิดีโอจากไฟล์หรือ URL และตรวจสอบความพร้อมก่อนส่งต่อ
---

# Ingestion — Draft

- บันทึก source URL หรือ source file reference
- เก็บเวลาที่รับงานและ metadata ที่ตรวจสอบได้
- ตรวจ live/VOD status และความพร้อมในการเข้าถึง
- ตรวจ duration, codecs, resolution และ timestamp basis เมื่อทำได้
- ไม่ดาวน์โหลดหรือข้ามข้อจำกัดการเข้าถึงโดยไม่ได้รับอนุญาต
- สร้าง job record และบันทึกผล ingestion
- เมื่อ source unavailable ให้บันทึกเหตุผลและหยุดอย่างปลอดภัย
