# 📂 File Organizer

A lightweight Python command-line tool that automatically sorts files in any directory into tidy sub-folders by type: **PDFs**, **Images**, **Videos**, and **Documents**.

---

## 📋 Description

Cluttered download folders and desktops are a common pain point.  
**File Organizer** solves this by scanning a target directory and moving each recognized file into the appropriate category folder — creating those folders automatically if they don't already exist.  
Unrecognized file types are left untouched, and existing files are never silently overwritten.

---

## ✨ Features

- 📁 Auto-creates category folders (`PDFs/`, `Images/`, `Videos/`, `Documents/`)
- 🔄 Handles duplicate file names by appending a counter (e.g. `report_1.pdf`)
- 🛡️ Skips hidden files, sub-directories, and the script itself
- ⚙️ Easy to configure — just edit the `FILE_CATEGORIES` dictionary
- 📝 Detailed logging output and a summary report after each run
- 🚨 Graceful error handling for missing directories and permission errors

---

## 🛠️ Technologies Used

| Tool / Library | Purpose |
|----------------|---------|
| Python 3.8+    | Core language |
| `os`           | Path and directory operations |
| `shutil`       | Moving files across the filesystem |
| `sys`          | Reading command-line arguments and exiting |
| `logging`      | Structured, timestamped log output |

No third-party packages required — only the Python standard library.

---

## 🚀 How to Run

### Prerequisites

- Python 3.8 or higher installed  
  Check with: `python --version`

### Steps

1. **Clone the repository**

   ```bash
   git clone https://github.com/jjpalacioz/fileorganiezer.git
   cd fileorganiezer
   ```

2. **Run the organizer**

   Organize a specific directory:

   ```bash
   python main.py /path/to/your/folder
   ```

   Or organize the current working directory:

   ```bash
   python main.py
   ```

3. **Review the summary**  
   After the script finishes you will see a summary table in the terminal showing how many files were moved into each category.

---

## 📖 Example of Usage

Suppose your `Downloads/` folder looks like this before running the script:

```
Downloads/
├── invoice_march.pdf
├── vacation_photo.jpg
├── project_notes.docx
├── tutorial.mp4
├── logo.png
└── mystery_file.xyz
```

Run:

```bash
python main.py ~/Downloads
```

After the script runs:

```
Downloads/
├── PDFs/
│   └── invoice_march.pdf
├── Images/
│   ├── vacation_photo.jpg
│   └── logo.png
├── Videos/
│   └── tutorial.mp4
├── Documents/
│   └── project_notes.docx
└── mystery_file.xyz        ← unrecognized, left in place
```

Terminal output:

```
==================================================
  ORGANIZATION SUMMARY
==================================================

📁  PDFs (1 file(s))
    • invoice_march.pdf

📁  Images (2 file(s))
    • vacation_photo.jpg
    • logo.png

📁  Videos (1 file(s))
    • tutorial.mp4

📁  Documents (1 file(s))
    • project_notes.docx

📁  Skipped (1 file(s))
    • mystery_file.xyz

==================================================
```

---

## ⚙️ Customization

Open `main.py` and edit the `FILE_CATEGORIES` dictionary at the top of the file to add new categories or new extensions:

```python
FILE_CATEGORIES = {
    "PDFs":      [".pdf"],
    "Images":    [".jpg", ".jpeg", ".png", ...],
    "Videos":    [".mp4", ".mov", ...],
    "Documents": [".doc", ".docx", ...],
    # Add your own category:
    "Audio":     [".mp3", ".wav", ".flac"],
}
```

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

> Built as a portfolio project to demonstrate clean Python code, good practices, and real-world utility. 🚀