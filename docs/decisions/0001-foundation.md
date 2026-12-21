# Decision 0001: Foundation-first

- Status: Proposed
- Decision: เริ่มจากเก็บต้นฉบับและทำ architecture/data contracts ก่อนเชื่อมเครื่องมือจริง
- Reason: ลดความเสี่ยงจากการตีความเอกสารเดิมผิด และทำให้แต่ละ module ทดสอบแยกกันได้
- Consequence: schema ในรุ่นแรกเป็น draft ต้องปรับเมื่อได้ตรวจ Google Sheets และตัวอย่างงานจริง
