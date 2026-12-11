# Week 5 Lab: Docker and Multithreading

โปรเจกต์นี้เป็น Flask server สำหรับบันทึกการกดปุ่ม และโปรแกรมจำลองผู้ใช้หลายคนด้วย Python multithreading

## โครงสร้างโปรเจกต์

```text
.
├── app/
│   ├── app.py
│   └── templates/index.html
├── users.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## วิธีใช้งาน

สร้าง Docker image จากโฟลเดอร์โปรเจกต์:

```powershell
docker build -t button-click-logger .
```

เริ่ม Flask server บน Windows PowerShell:

```powershell
docker run --rm -p 5000:5000 -v "${PWD}\app:/app/app" button-click-logger
```

เปิด `http://localhost:5000` เพื่อดูหน้าเว็บ

## ทดสอบ Multithreading

ขณะ Docker container กำลังทำงาน ให้เปิด PowerShell อีกหน้าต่างหนึ่งแล้วรัน:

```powershell
python users.py
```

โปรแกรมจะจำลองผู้ใช้ 10 คน โดยแต่ละคนส่งคำขอกดปุ่ม 5 ครั้งไปยัง server ผลลัพธ์จะถูกบันทึกใน `app/log.txt` ซึ่งเป็นไฟล์ runtime และไม่ถูก commit ขึ้น GitHub

