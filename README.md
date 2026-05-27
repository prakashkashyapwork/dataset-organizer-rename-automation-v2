# Dataset Organizer Automation V2 📂⚙️

A Python automation project that organizes messy files into categorized folders and automatically renames image files sequentially.

## Features

* Reads files dynamically from input folder
* Detects file extensions automatically
* Organizes files into categories
* Automatically creates folders
* Renames image files sequentially
* Ignores unsupported files

## Example

Before:

```bash
dog.jpg
cat.png
notes.txt
report.pdf
```

After:

```bash
Images/
    image_1.jpg
    image_2.png

Texts/
    notes.txt

PDFs/
    report.pdf
```

## Technologies Used

* Python
* os module
* shutil module
* Git
* GitHub

## Project Structure

```bash
dataset_organizer_v2/
│
├── input_files/
├── organized_files/
│   ├── Images/
│   ├── PDFs/
│   └── Texts/
│
├── script.py
├── README.md
└── .gitignore
```

## How to Run

```bash
python script.py
```

## Future Improvements

* CSV logging
* Undo / rollback system
* Duplicate file handling
* GUI version
* AI-based file classification

```
```
