# 💊 ระบบจัดการคลังยา — โรงพยาบาลพิชัย

![Django](https://img.shields.io/badge/Django-6.0-green?style=for-the-badge&logo=django)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![SQLite](https://img.shields.io/badge/Database-SQLite3-lightgrey?style=for-the-badge&logo=sqlite)
![ICT12367](https://img.shields.io/badge/Course-ICT12367-orange?style=for-the-badge)

> ระบบจัดการคลังยาโรงพยาบาล พัฒนาด้วย Django Framework (MVT Architecture)  
> Theme: 🟣 สีม่วง Gradient | Layout: Hero + Floating Cards

---

## 📸 หน้าตาเว็บไซต์

### 🏠 หน้าหลัก — รายการยาทั้งหมด
![หน้าหลัก](screenshot_index.png)

### ➕ หน้าเพิ่มรายการยาใหม่
![หน้าเพิ่มยา](screenshot_add.png)

### 📊 หน้าสถิติ & เกี่ยวกับระบบ
![หน้าสถิติ](screenshot_about.png)

### 🗑️ หน้ายืนยันการลบ
![หน้ายืนยันลบ](screenshot_delete.png)

---

## ✅ ฟีเจอร์ของระบบ

- 📋 แสดงรายการยาในรูปแบบตาราง พร้อม Floating KPI Cards
- 🔍 ค้นหาตาม **ชื่อยา / รหัสยา** (เงื่อนไขที่ 1)
- 💊 กรองตาม **หมวดหมู่ยา** (เงื่อนไขที่ 2)
- ➕ เพิ่มรายการยาใหม่
- ✏️ แก้ไขข้อมูลยา
- 🗑️ ลบรายการยาพร้อมหน้ายืนยันก่อนลบ
- 🎨 UI Theme สีม่วง Gradient สวยงาม
- 🔐 Django Admin Panel

---

## 🗂️ โครงสร้างโปรเจกต์

```
hospital3_v0.2/
├── manage.py
├── setup_and_run.bat        ← รันไฟล์นี้ครั้งแรก (Windows)
├── add_medicines.py         ← สคริปต์เพิ่มข้อมูลตัวอย่าง 15 รายการ
├── README.md
├── screenshot_index.png
├── screenshot_add.png
├── screenshot_about.png
├── screenshot_delete.png
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── myapp/
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── admin.py
    ├── urls.py
    ├── migrations/
    │   └── 0001_initial.py
    └── templates/
        ├── base.html
        ├── index.html
        ├── form.html
        ├── confirm_delete.html
        └── about.html
```

---

## 🗃️ โมเดล Medicine (10 Fields)

| Field | Type | คำอธิบาย |
|-------|------|-----------|
| `med_code` | CharField | รหัสยา (unique) |
| `name` | CharField | ชื่อยา |
| `category` | CharField | หมวดหมู่ยา (8 หมวด) |
| `unit` | CharField | หน่วย (เม็ด/แคปซูล/ขวด ฯลฯ) |
| `stock` | PositiveIntegerField | จำนวนคงเหลือ |
| `price` | DecimalField | ราคาต่อหน่วย (บาท) |
| `supplier` | CharField | บริษัทผู้ผลิต/จำหน่าย |
| `expire_date` | DateField | วันหมดอายุ |
| `status` | CharField | สถานะ (พร้อมใช้/ใกล้หมด/หมดสต็อก) |
| `note` | TextField | หมายเหตุ |

---

## ⚙️ การติดตั้งและใช้งาน

### วิธีที่ 1 — ใช้ไฟล์ Setup (แนะนำสำหรับ Windows)

```
ดับเบิลคลิก setup_and_run.bat
```

### วิธีที่ 2 — รันเองทีละขั้น

```bash
# 1. ติดตั้ง Django
pip install django

# 2. สร้างฐานข้อมูล
python manage.py migrate

# 3. สร้าง Admin
python manage.py createsuperuser

# 4. เพิ่มข้อมูลตัวอย่าง 15 รายการ
python manage.py shell -c "exec(open('add_medicines.py', encoding='utf-8').read())"

# 5. รันเซิร์ฟเวอร์
python manage.py runserver
```

### เปิดเว็บไซต์

```
หน้าหลัก  →  http://127.0.0.1:8000
Admin     →  http://127.0.0.1:8000/admin
```

---

## 🔐 ข้อมูล Admin

| | |
|--|--|
| Username | `admin` |
| Password | `ict12367` |

---

## 📄 URL ทั้งหมด

| URL | คำอธิบาย |
|-----|-----------|
| `/` | หน้าหลัก — รายการยา |
| `/add/` | เพิ่มยาใหม่ |
| `/edit/<id>/` | แก้ไขข้อมูลยา |
| `/delete/<id>/` | ลบรายการยา |
| `/about/` | สถิติและเกี่ยวกับระบบ |
| `/admin/` | Django Admin |

---

## 🛠️ เทคโนโลยีที่ใช้

| เทคโนโลยี | รายละเอียด |
|-----------|------------|
| Python 3.x | ภาษาโปรแกรมหลัก |
| Django 6.0 | Web Framework (MVT) |
| SQLite3 | ฐานข้อมูล |
| Bootstrap 5.3 | CSS Framework |
| Bootstrap Icons | ไอคอน |
| Google Fonts (Sarabun) | ฟอนต์ภาษาไทย |

---

## 📌 เกณฑ์การให้คะแนน

| เกณฑ์ | สถานะ |
|-------|-------|
| ใช้ Django Framework | ✅ |
| สถาปัตยกรรม MVT | ✅ |
| ฐานข้อมูลอย่างน้อย 1 ตาราง | ✅ ตาราง Medicine |
| แสดงข้อมูลจากฐานข้อมูล | ✅ |
| ค้นหาอย่างน้อย 2 เงื่อนไข | ✅ ชื่อ/รหัสยา + หมวดหมู่ |
| แก้ไขข้อมูล | ✅ |
| ลบข้อมูลพร้อมแจ้งเตือน | ✅ |
| UI เหมาะสมกับระบบ | ✅ Theme คลังยา Gradient |
| รูปหน้าเว็บประกอบ | ✅ 4 รูป |

---

**ICT12367** — การพัฒนาเว็บด้วย Django Framework
