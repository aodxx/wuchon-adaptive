# Source Audit — Initial

## Source inspected
`legacy/SKILL.original.md`

ชื่อในเอกสาร: WUCHON INSIGHT End-to-End Pipeline (v4 Architecture)

## สิ่งที่เอกสารระบุ
- สองเส้นทางรับงาน: Scheduled/Evening VOD batch และ On-Demand Live-DVR
- แหล่งตรวจตารางแข่งขัน 4 แหล่ง
- Tool contracts สำหรับ YouTube, TTS, Drive, Apps Script uploader และ Sheets
- State machine ตั้งแต่ DISCOVERED ถึง LOGGED พร้อม RETRY/FAILED/SKIPPED
- Confidence Engine ใช้ Stadium 25, Date 25, Pair 20, Bull names 30
- Recovery/backoff สูงสุด 5 ครั้ง
- QC 4 ด้าน: Video, Audio, Match Data, File Integrity
- Wan Phra gate, deduplication, upload chunking และ batch timeout safety
- Google Sheet ระบุ 8 tabs: Dashboard, Fight_Program, Match_Log, Event_Master, Run_Log, Job_Queue, Error_Log, Creator_Feedback

## ประเด็นที่ต้องยืนยันก่อนใช้งานจริง
1. Google Sheet ID, Drive folder ID และสิทธิ์เข้าถึงยังไม่ได้ตรวจสอบกับบัญชีจริง
2. schema ของแต่ละ tab ยังไม่ครบ เพราะเอกสารไม่ได้แจกแจงคอลัมน์ทั้งหมด
3. tool names เป็นสัญญาที่เอกสารคาดหวัง ไม่ใช่หลักฐานว่า connector/runtime มีเครื่องมือเหล่านั้น
4. เกณฑ์ confidence 85/60 และน้ำหนักคะแนนยังไม่มีผลทดสอบรองรับในเอกสาร
5. กฎวันพระและการจัดการ rerun ต้องยืนยันกับข้อมูลสนามจริง ไม่ควรตัดสินจากวันที่อย่างเดียว
6. ค่ารูปแบบภาพ/เสียง, bitrate, frame rate, zoom, slow motion และขนาดไฟล์เป็น preset เดิม ไม่ควร hard-code เป็นกฎสากล
7. การใช้ local `tx_state/*.state.json` คู่กับ Job_Queue ต้องกำหนดแหล่งสถานะหลักให้ชัด
8. ต้องตรวจสอบสิทธิ์/เงื่อนไขการเข้าถึง YouTube Live DVR และการจัดเก็บไฟล์
9. การลบไฟล์ต้นฉบับต้องมี retention policy และการอนุมัติชัดเจน

## ข้อสรุป
ใช้เอกสารนี้เป็น baseline ด้าน workflow และ reliability patterns ได้ แต่ยังไม่ควรนำไป execute อัตโนมัติโดยตรง จนกว่าจะตรวจ schema, tools, credentials, policy และทดสอบกับวิดีโอจริง
