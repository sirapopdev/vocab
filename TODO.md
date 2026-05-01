# TODO - Vocabulary Django Learning Project

## สถานะตอนนี้

- [x] สร้าง Django project ชื่อ `config`
- [x] สร้าง Django app ชื่อ `vocabulary`
- [x] เพิ่ม `vocabulary` เข้า `INSTALLED_APPS`
- [x] สร้าง model `Word`
- [x] เชื่อม `Word` กับ user ผ่าน `ForeignKey`
- [x] สร้าง migration ด้วย `makemigrations`
- [x] รัน migration ไปยัง Supabase PostgreSQL ด้วย `migrate`
- [x] เข้า Django admin ได้แล้ว
- [x] register `Word` ใน admin แล้ว
- [x] สร้างหน้าแรกสำหรับแสดงคำศัพท์ของ user ที่ login อยู่

## โครงสร้างที่ควรเข้าใจ

- `config/settings.py` ตั้งค่าโปรเจกต์ เช่น database, installed apps, template folder, login URL
- `config/urls.py` เป็น URL หลักของโปรเจกต์
- `vocabulary/models.py` กำหนดโครงสร้างตารางคำศัพท์
- `vocabulary/admin.py` บอก Django admin ให้จัดการ model ได้
- `vocabulary/views.py` เขียน logic ว่าแต่ละหน้าเว็บทำอะไร
- `vocabulary/urls.py` กำหนด URL ของ app vocabulary
- `templates/vocabulary/word_list.html` เป็น HTML ที่แสดงผลคำศัพท์

## ขั้นตอนต่อไป

### 1. ทำหน้าเพิ่มคำศัพท์

- [ ] สร้างไฟล์ `vocabulary/forms.py`
- [ ] สร้าง `WordForm` จาก model `Word`
- [ ] เพิ่ม view `word_create` ใน `vocabulary/views.py`
- [ ] เพิ่ม URL `/words/new/` ใน `vocabulary/urls.py`
- [ ] สร้าง template `templates/vocabulary/word_form.html`
- [ ] ในหน้า `word_list.html` เพิ่มลิงก์ไปหน้าเพิ่มคำศัพท์
- [ ] เมื่อ save ต้องผูกคำศัพท์กับ user ปัจจุบันด้วย `word.user = request.user`
- [ ] หลัง save สำเร็จ redirect กลับไปหน้า list

เป้าหมายของขั้นนี้:

```text
user login -> กด Add word -> กรอกคำศัพท์ -> Save -> เห็นคำใหม่ในหน้า list
```

โค้ดหลักที่ต้องเข้าใจในขั้นนี้:

```python
word = form.save(commit=False)
word.user = request.user
word.save()
```

เหตุผลที่ต้องใช้ `commit=False`:

```text
เรายัง save ลง database ทันทีไม่ได้ เพราะ form ไม่มี field user
เราต้องใส่ user จาก request.user ก่อน แล้วค่อย save จริง
```

### 2. ทำ template หลัก

- [ ] สร้าง `templates/base.html`
- [ ] ย้าย HTML โครงหลัก เช่น `<html>`, `<head>`, `<body>` ไปไว้ใน base
- [ ] ให้ `word_list.html` ใช้ `{% extends "base.html" %}`

### 3. ทำหน้าแก้ไขคำศัพท์

- [ ] เพิ่ม view `word_update`
- [ ] เพิ่ม URL `/words/<id>/edit/`
- [ ] ใช้ `get_object_or_404(Word, pk=pk, user=request.user)`
- [ ] ห้ามแก้คำศัพท์ของ user คนอื่น

### 4. ทำหน้าลบคำศัพท์

- [ ] เพิ่ม view `word_delete`
- [ ] เพิ่ม URL `/words/<id>/delete/`
- [ ] สร้างหน้า confirm ก่อนลบ
- [ ] ห้ามลบคำศัพท์ของ user คนอื่น

### 5. ทำ login/logout ของเว็บเอง

- [ ] เพิ่ม URL `/accounts/login/`
- [ ] เพิ่ม URL `/accounts/logout/`
- [ ] เปลี่ยน `LOGIN_URL` จาก `/admin/login/` เป็นชื่อ URL login ของเว็บเอง
- [ ] สร้าง template login

### 6. ทำระบบสมัครสมาชิก

- [ ] ใช้ `UserCreationForm`
- [ ] สร้าง view `signup`
- [ ] สร้าง URL `/accounts/signup/`
- [ ] login อัตโนมัติหลังสมัครสำเร็จ

### 7. เพิ่ม search

- [ ] เพิ่มช่องค้นหาคำศัพท์ใน `word_list.html`
- [ ] อ่านค่า `q` จาก query string
- [ ] filter ด้วย `term__icontains=q`

### 8. ปรับ admin ให้อ่านง่ายขึ้น

- [ ] ใช้ `ModelAdmin`
- [ ] เพิ่ม `list_display`
- [ ] เพิ่ม `search_fields`
- [ ] เพิ่ม `list_filter`

### 9. ความปลอดภัยและ Git

- [ ] อย่า commit `.env`
- [ ] อย่าเก็บ password จริงไว้ใน README หรือไฟล์ที่ commit
- [ ] ใช้ `.env.example` เป็นตัวอย่างแทน
- [ ] ตรวจว่า `.gitignore` ignore `.env` และ `.venv/`
- [ ] commit เมื่อแต่ละ feature เสร็จ

## เป้าหมายใหญ่

สร้างเว็บ vocabulary ที่ user แต่ละคนสามารถ login แล้วจัดการคำศัพท์ของตัวเองได้ โดยไม่เห็นข้อมูลของ user คนอื่น
