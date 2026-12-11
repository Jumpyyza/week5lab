# แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย (Concurrent Network Programming)

รายวิชา: network programming
เสนอ: a ajan siwakun  
จัดทำโดย: ธนดล จิตหาญ 6814951009

---

## 📌 สรุปแบบฝึกหัด

Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดเรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบไปด้วย 2 ส่วนหลักคือ:

1. **Multithreading** - การดาวน์โหลดข้อมูลพร้อมกันด้วยการแบ่ง Thread
2. **Asynchronous Programming** - การใช้ `asyncio` และ `aiohttp` เพื่อดึงข้อมูลแบบไม่บล็อกการทำงาน (Non-blocking I/O)

---

## 📁 โครงสร้างโปรเจกต์

```text
my-network-concurrency-lab/
├── Multithreading/             # โฟลเดอร์สำหรับแบบฝึกหัดที่ 1
│   ├── Multithreading.py
│   └── images/                 # โฟลเดอร์เก็บภาพผลลัพธ์ของแบบฝึกหัดที่ 1
│       └── result_mt.png
├── Asynchronous/               # โฟลเดอร์สำหรับแบบฝึกหัดที่ 2
│   ├── Asynchronous.py
│   └── images/                 # โฟลเดอร์เก็บภาพผลลัพธ์ของแบบฝึกหัดที่ 2
│       └── result_async.png
├── .gitignore                  # เพื่อไม่ให้อัปโหลดโฟลเดอร์ venv/ และไฟล์ขยะขึ้น GitHub
└── README.md                   # ไฟล์หน้าแรกสำหรับอธิบายโปรเจกต์
```

---

## ⚙️ วิธีการทดสอบและรันโปรแกรม

### 1. การติดตั้งไลบรารีที่จำเป็น

```bash
# ติดตั้งสำหรับการทดสอบ Multithreading
pip install requests

# ติดตั้งสำหรับการทดสอบ Asynchronous
pip install aiohttp
```

### 2. การรันแบบฝึกหัดที่ 1 (Multithreading)

```bash
python Multithreading/Multithreading.py
```

### 3. การรันแบบฝึกหัดที่ 2 (Asynchronous)

```bash
python Asynchronous/Asynchronous.py
```

---

## 📸 ผลการทำงานและคำอธิบาย

### 🔴 แบบฝึกหัดที่ 1: Multithreading

เป็นการใช้ไลบรารี `threading` ในการเริ่มดาวน์โหลดหน้าเว็บต่างๆ พร้อมกันในเวลาเดียว โดยไม่ต้องรอให้อีกงานเสร็จสิ้นก่อน

**ภาพผลลัพธ์การรัน:** ![<img width="791" height="250" alt="image" src="https://github.com/user-attachments/assets/3b4c5af0-85f6-405c-a493-12f327e27792" />

*คำอธิบายภาพ: จากภาพด้านบน จะสังเกตเห็นว่าการพิมพ์ข้อความ `Starting download` สำหรับทุก URL เกิดขึ้นไล่เลี่ยกันทันที ซึ่งแสดงให้เห็นว่า Threads ได้ทำหน้าที่ทำงานขนานกันไปพร้อมๆ กัน*

---

### 🔵 แบบฝึกหัดที่ 2: Asynchronous Programming (Asyncio)

เป็นการพัฒนาแบบไม่ซิงโครนัส โดยการนำไลบรารี `asyncio` และ `aiohttp` เข้ามาช่วยจัดการงานที่ต้องรอข้อมูลเครือข่ายโดยใช้ทรัพยากรระบบน้อยกว่าการใช้ Thread

**ภาพผลลัพธ์การรัน:** <img width="498" height="182" alt="image" src="https://github.com/user-attachments/assets/1d8899cd-82f9-42fa-bbd8-ebb8e30d180b" />

*คำอธิบายภาพ: โปรแกรมสามารถรันงานพร้อมกันได้โดยทำงานภายใต้ Event Loop ตัวเดียว ช่วยลดภาระการจัดสรรหน่วยความจำและ CPU ประสิทธิภาพสูงกว่าในการทำงานระดับที่ปริมาณ connection สูง*
