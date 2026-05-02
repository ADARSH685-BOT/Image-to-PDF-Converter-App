<div align="center">

<br/>

```
██╗███╗   ███╗ ██████╗      ██████╗      ██████╗ ██████╗ ███████╗
██║████╗ ████║██╔════╝     ╚════██╗     ██╔══██╗██╔══██╗██╔════╝
██║██╔████╔██║██║  ███╗     █████╔╝     ██████╔╝██║  ██║█████╗  
██║██║╚██╔╝██║██║   ██║    ██╔═══╝      ██╔═══╝ ██║  ██║██╔══╝  
██║██║ ╚═╝ ██║╚██████╔╝    ███████╗     ██║     ██████╔╝██║     
╚═╝╚═╝     ╚═╝ ╚═════╝     ╚══════╝     ╚═╝     ╚═════╝ ╚═╝     
```

# 🖼️ Image to PDF Converter

### *Convert any image into a polished PDF — instantly, beautifully, locally.*

<br/>

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Mac%20%7C%20Linux-lightgrey?style=for-the-badge)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-orange?style=for-the-badge)](https://github.com/ADARSH685-BOT/Image-to-PDF-Converter-App/pulls)
[![Stars](https://img.shields.io/github/stars/ADARSH685-BOT/Image-to-PDF-Converter-App?style=for-the-badge&color=yellow)](https://github.com/ADARSH685-BOT/Image-to-PDF-Converter-App/stargazers)

<br/>

---

</div>

## 📸 What Is This?

**Image to PDF Converter** is a lightweight, offline Python desktop app that lets you convert one or multiple images into a single PDF file — no internet required, no watermarks, no limits.

Whether you're scanning notes, merging photos, or preparing documents, this tool makes the process **drag-and-drop simple**.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🖼️ **Multi-format Support** | JPG, PNG, WEBP, BMP, GIF and more |
| 📄 **Batch Conversion** | Combine multiple images into one PDF |
| 🔀 **Custom Page Order** | Reorder images before converting |
| 👁️ **Thumbnail Preview** | See your images before you export |
| 📊 **Progress Bar** | Real-time conversion feedback |
| 💾 **Custom Save Location** | Choose exactly where your PDF goes |
| 🚫 **100% Offline** | Your files never leave your machine |
| ⚡ **Keyboard Shortcuts** | `Ctrl+O` to open, `Ctrl+Enter` to convert |

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/ADARSH685-BOT/Image-to-PDF-Converter-App.git
cd Image-to-PDF-Converter-App
```

### 2. Install Dependencies

```bash
pip install pillow pypdf tkinterdnd2
```

### 3. Run the App

```bash
python image2pdf.py
```

> That's it. Three commands and you're converting. 🎉

---

## 🖥️ Command Line Usage

Prefer the terminal? You've got it:

```bash
# Convert a single image
python image2pdf.py photo.jpg

# Merge multiple images into one PDF
python image2pdf.py img1.jpg img2.png img3.webp -o my_document.pdf

# Specify output filename
python image2pdf.py *.jpg -o output.pdf
```

---

## 📦 Dependencies

```
pillow        → Image loading, resizing, format conversion
pypdf         → PDF creation and page management
tkinterdnd2   → Drag-and-drop support in the GUI
tkinter       → GUI framework (built into Python)
```

Install all at once:

```bash
pip install pillow pypdf tkinterdnd2
```

---

## 🗂️ Project Structure

```
Image-to-PDF-Converter-App/
│
├── image2pdf.py          # Main application entry point
├── requirements.txt      # Python dependencies
├── README.md             # You are here
└── LICENSE               # MIT License
```

---

## 🛣️ Roadmap

- [x] Single & multi-image conversion
- [x] GUI with thumbnail preview
- [x] Drag-and-drop support
- [x] Custom output path
- [ ] PDF compression options
- [ ] Dark mode UI
- [ ] Page size selector (A4, Letter, Custom)
- [ ] Reorder via drag-and-drop in preview
- [ ] Executable installer (`.exe` / `.dmg`)

---

## 🤝 Contributing

Contributions are warmly welcome! Here's how to get started:

```bash
# Fork the repo, then:
git checkout -b feature/your-feature-name
git commit -m "Add your feature"
git push origin feature/your-feature-name
# Open a Pull Request 🎯
```

---

## 🐛 Found a Bug?

Open an issue with:
- Your OS and Python version
- Steps to reproduce
- Screenshot if possible

👉 [Open an Issue](https://github.com/ADARSH685-BOT/Image-to-PDF-Converter-App/issues)

---

## 📄 License

This project is licensed under the **MIT License** — free to use, modify, and distribute.

See the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ by [ADARSH685-BOT](https://github.com/ADARSH685-BOT)**

*If this project helped you, please consider giving it a ⭐ — it means a lot!*

[![Star this repo](https://img.shields.io/badge/⭐_Star_this_repo-black?style=for-the-badge)](https://github.com/ADARSH685-BOT/Image-to-PDF-Converter-App)

</div>