# QR Code Generator — مولّد رموز الاستجابة السريعة (QR)

### العربية

تطبيق سطح مكتب بواجهة رسومية مبني بلغة **Python** ومكتبة **Tkinter** لتوليد وحفظ رموز `QR Code` بصيغة `PNG` لبيانات الطلاب أو البطاقات التعريفية (الاسم، القسم، المستوى، والرقم التعريفي) مع التحقق التلقائي من صحة المدخلات واختيار مجلد الحفظ.

### English

A lightweight desktop GUI application built with **Python** and **Tkinter** for generating and saving `QR Code` PNG images from structured record fields (*Name*, *Department*, *Level*, and *ID*) with built-in input validation and folder selection.

---

## Features | المميزات

- Simple desktop interface using `Tkinter`.
- Validates that the **Name** contains no invalid special characters and that the **ID** is numeric.
- Lets you choose a custom output file name and destination folder.
- Includes both Python source versions and a ready-to-run Windows executable (`QR-Application.exe`).

---

## Repository Structure | هيكل الملفات

| File | Description |
| :--- | :--- |
| `QR-Application.py` | Enhanced GUI version with custom output folder browser (`filedialog`). |
| `QR-Project.py` | Core GUI version saving generated QR images directly to the working directory. |
| `QR-Application.exe` | Standalone Windows executable build. |
| `QRlogo.png` | Banner logo loaded by the application window (keep next to the script/executable). |
| `requirements.txt` | Python dependency list (`qrcode[pil]`). |

---

## How to Run | طريقة التشغيل

### Option 1: Run from Python Source
```bash
git clone https://github.com/hassan-hamed/Qr-Generator.git
cd Qr-Generator
pip install -r requirements.txt
python QR-Application.py
```

### Option 2: Run on Windows directly
Double-click `QR-Application.exe` (keep `QRlogo.png` in the same folder).
