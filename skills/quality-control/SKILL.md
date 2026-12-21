---
name: quality-control
status: draft
description: ตรวจคุณภาพวิดีโอ เสียง ข้อมูลการแข่งขัน และไฟล์ก่อนเผยแพร่
---

# Quality Control — Draft

ตรวจแยกเป็น 4 กลุ่ม:
1. Video integrity: decode, container, dimensions, frame rate, orientation, black/frozen frames
2. Audio integrity: stream presence, clipping, silence, sync, speech completeness
3. Match data: identity, pair number, corner colors, labels, timestamps
4. File integrity: file size, checksum, MIME type, upload read-back/playability

QC ต้องคืน PASS / FAIL / NEEDS_REVIEW พร้อมหลักฐานและรายการปัญหา
ห้ามใช้ค่าความละเอียด, fps, loudness หรือ bitrate เดิมเป็นค่าบังคับจนกว่าจะอนุมัติ output profile
