# Architecture

## เป้าหมาย
สร้าง pipeline ที่รับวิดีโอการแข่งขันและผลิตผลงานที่ตรวจสอบย้อนกลับได้ โดยการตัดสินใจเลือกช่วงวิดีโออิงเหตุการณ์จริง ไม่ใช่ความยาวคลิปที่กำหนดตายตัว

## Logical components

1. **Ingestion** — รับ URL/ไฟล์ ตรวจสถานะ แหล่งที่มา ความพร้อมใช้งาน และข้อมูลทางเทคนิค
2. **Match Intelligence** — จับคู่สนาม วันที่ หมายเลขคู่ และชื่อวัวกับข้อมูลโปรแกรม
3. **Adaptive Analysis** — ตรวจเหตุการณ์สำคัญ สร้าง timeline ให้คะแนน และเลือกขอบเขตคลิป
4. **Production** — ประกอบภาพ เสียง คำบรรยาย กราฟิก และส่งออก
5. **Quality Control** — ตรวจความสมบูรณ์วิดีโอ เสียง ข้อมูล และไฟล์แยกจากกัน
6. **Job Management** — คิวงาน สถานะ การลองใหม่ การกู้คืน และบันทึกผล

## Data flow

`Source -> Ingestion -> Match Verification -> Event Analysis -> Clip Plan -> Render -> QC -> Upload -> Read-back Logging`

ทุกขั้นต้องรับ `job_id` และข้อมูลอ้างอิงต้นทางเดียวกัน พร้อมบันทึกผลลัพธ์และ error ที่เกิดขึ้น

## State model

สถานะหลักที่เสนอ:
`DISCOVERED -> VERIFIED -> EXTRACTED -> ANALYZED -> RENDERED -> QA_PASSED -> UPLOADED -> LOGGED`

สถานะควบคุม:
`RETRY_WAIT`, `FAILED`, `SKIPPED`, `CANCELLED`

ข้อกำหนด: transition ต้องตรวจสอบได้ ห้ามข้าม QC และห้ามลบ source/intermediate files จนกว่าจะผ่านเงื่อนไข retention ที่อนุมัติ

## Adaptive clip policy

- ไม่มี target duration บังคับ
- เก็บ source timestamps ทุก event และทุก clip segment
- เลือกเหตุการณ์ตามความสำคัญ ความต่อเนื่อง และบริบทก่อน/หลังเหตุการณ์
- ไม่ตัดกลาง action หากขอบเขตยังไม่ปลอดภัย
- ตรวจ slow-motion ซ้ำกับช่วงต้นฉบับ
- แยกคะแนนความมั่นใจของการระบุคู่และการตรวจเหตุการณ์
- หากหลักฐานไม่พอ ให้ส่งตรวจคน ไม่สร้างข้อเท็จจริงขึ้นเอง

## Persistence

Persistent Job Queue/Database เป็นแหล่งสถานะหลัก (source of truth) ที่ควรพัฒนาให้ชัดเจน ส่วนไฟล์ checkpoint ในเครื่องเป็น cache/recovery aid เท่านั้น ไม่ควรเป็นแหล่งข้อมูลหลักเพียงแห่งเดียว

## Storage boundary

- Git: source code, skills, schemas, tests, documentation
- Drive/Object Storage: source videos, rendered videos, QA artifacts
- Database/Sheets: match metadata, jobs, event records, run/error logs, feedback

ห้ามเก็บวิดีโอขนาดใหญ่และ credentials ใน Git repository
