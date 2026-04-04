# 🛡️ Aegis Forensics

Aegis Forensics is a lightweight **Digital Forensics & Incident Response (DFIR) triage tool** designed for rapid inspection and analysis of files.  
It enables quick identification of suspicious indicators across multiple file formats and provides structured risk classification.

---

## 🌐 Live Demo

🔗 https://aegis-forensics-cfu4ugtgfne3bk85ztg7z6.streamlit.app/

---

## 🚀 Features

- 📄 PDF Analysis (Structure + Metadata + Deep Analysis)  
- 🖼️ Image Forensics (EXIF + Strings)  
- 🧪 Binary / EXE Analysis (Strings + Indicators)  
- 📄 DOCX Analysis (Content Inspection)  
- 📦 ZIP Analysis (Suspicious File Detection)  
- 🧠 Intelligent Risk Classification (Low / Medium / High)  

---

## 📂 Supported File Types

- `.pdf`  
- `.jpg` / `.jpeg` / `.png`  
- `.bin` / `.exe`  
- `.docx`  
- `.zip`  

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

    git clone https://github.com/DibyanshuSah/aegis-forensics.git
    cd aegis-forensics

---

### 2. Install Python Dependencies

    pip install -r requirements.txt

---

### 3. Install External Tools (IMPORTANT)

This tool integrates with standard forensic utilities for full functionality.

---

### 🔹 ExifTool (Required)

Download: https://exiftool.org/  

Verify installation:

    exiftool -ver

---

### 🔹 Strings (Optional but Recommended)

Download:  
https://learn.microsoft.com/en-us/sysinternals/downloads/strings  

---

### 🔹 PDF Tools

Download:

- PDFiD → https://blog.didierstevens.com/programs/pdf-tools/  
- PDF Parser → https://blog.didierstevens.com/programs/pdf-tools/  

Place in project root:

- pdfid.py  
- pdf-parser.py  

---

## ▶️ Run the Application

    streamlit run app.py

---

## ⚠️ Important Notes

- External tools are required for full functionality  
- Without them → tool runs in **limited mode**  
- Cloud deployments may not support external binaries  
- Recommended usage: **Local DFIR environment**  

---

## 🧠 Use Case

- DFIR triage  
- Suspicious file analysis  
- Security consulting workflows  
- Learning and practice  

---

## 💡 Positioning

> Aegis Forensics is a **lightweight DFIR triage system**, not a full forensic suite.  
> It is optimized for rapid analysis and early-stage investigation.

---

## 👨‍💻 Author

**Dibyanshu Sah**

---

## ⭐ Support

If you find this useful, consider giving it a ⭐ on GitHub.
