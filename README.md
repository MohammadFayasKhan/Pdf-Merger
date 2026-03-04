<h1 align="center">📄 PDF Merger</h1>

<p align="center">
  <b>A clean Python script that merges multiple PDF files into a single combined PDF — in seconds.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Library-PyPDF2-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Day-4%20of%20Daily%20Build-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
  <a href="https://www.linkedin.com/in/mohammadfayaskhan">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
</p>

---

## 📖 About

This is **Day 4** of my daily project-building challenge — one project shipped every single day until I land my first dev role.

Today's build: a **PDF Merger** that takes multiple PDF files and combines them into one clean output file. No online tools, no uploads, no privacy concerns — everything runs locally on your machine.

> **Edit the file list → Run the script → Get one merged PDF instantly.**

---

## ✨ Features

- 📎 Merges **any number of PDFs** into one output file
- 🔢 Maintains the **original page order** of each input file
- 🖥️ Runs **100% locally** — no internet, no cloud uploads
- 🗂️ Simple to customize — just edit the filenames list
- 🧹 Clean, well-commented beginner-friendly code

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core scripting language |
| `PyPDF2` | PDF reading, merging, and writing |

---

## 📁 Project Structure

```
Pdf-Merger/
├── main.py            # Core script
├── requirements.txt   # Dependencies
├── .gitignore         # Ignores merged output, venv, cache
├── LICENSE            # MIT License
└── README.md          # You're here!
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/MohammadFayasKhan/Pdf-Merger.git
cd Pdf-Merger
```

### 2. Set up a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your PDFs and run
Edit `main.py` to list your PDF filenames:
```python
pdfs = ["file1.pdf", "file2.pdf", "file3.pdf"]
```

Then run:
```bash
python main.py
```

The merged file will be saved as **`merged.pdf`** in the same folder.

---

## 💡 How It Works

```python
from PyPDF2 import PdfMerger

pdfs = ["one.pdf", "two.pdf", "three.pdf"]

merger = PdfMerger()

for pdf in pdfs:
    merger.append(pdf)   # Appends each PDF in order

merger.write("merged.pdf")   # Writes the combined output
merger.close()
```

`PdfMerger` reads each PDF and stitches them together page-by-page in the order you provide. The output is a single clean PDF with all pages combined.

---

## 📊 Example Output

```
  Added: one.pdf
  Added: two.pdf
  Added: three.pdf

✅ PDFs merged successfully → merged.pdf
```

---

## 🧠 Skills Demonstrated

- ✅ Python scripting fundamentals
- ✅ Third-party library integration (`PyPDF2`)
- ✅ File I/O and PDF manipulation in Python
- ✅ Clean loop-based design
- ✅ Practical automation — replaces manual online tools
- ✅ Proper GitHub repo setup

---

## 📅 Daily Build Challenge

This is **Day 4** of a public challenge where I build one project every day.  
Follow along on [LinkedIn](https://www.linkedin.com/in/mohammadfayaskhan) as I post daily updates.

| Day | Project | Repo |
|-----|---------|------|
| 01 | QR Code Generator | [View →](https://github.com/MohammadFayasKhan/qr-code-generator) |
| 02 | Internet Speed Test | [View →](https://github.com/MohammadFayasKhan/Internet-Speed-Test) |
| 03 | Password Strength Checker | [View →](https://github.com/MohammadFayasKhan/password-strength-checker) |
| 04 | PDF Merger | ✅ You're here |
| 05 | Coming soon... | ⏳ |

---

## 📄 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<p align="center">
  Made with ❤️ as part of a daily build challenge · <b>Day 4 of ∞</b><br/>
  <a href="https://www.linkedin.com/in/mohammadfayaskhan">Connect with me on LinkedIn</a> · <a href="https://github.com/MohammadFayasKhan">More projects on GitHub</a>
</p>
