# File Integrity Checker

A Python tool for verifying file integrity using the SHA-256 hashing algorithm.

---

#  Description

File Integrity Checker is a command-line application written in Python that allows users to generate, save, search, display, and verify SHA-256 hashes of files.

This project was created as part of my Cybersecurity learning journey to understand file integrity verification and cryptographic hashing.

---

#  Features

- Generate SHA-256 hash from any file
- Save file name and hash
- Search saved hashes
- Display all saved hashes
- Verify file integrity
- Exception handling
- Modular project structure

---

#  Technologies Used

- Python 3
- hashlib
- os
- File Handling
- Exception Handling

---

#  Learning Objectives

This project helped me practice:

- Python Functions
- Modular Programming
- File Handling
- SHA-256 Hashing
- Exception Handling
- String Manipulation
- Project Organization
- Git & GitHub Workflow

---

#  Project Structure

`text
file_integrity/
│
├── modules/
│   ├── comparison.py
│   ├── hash_manager.py
│   ├── save_hash.py
│   ├── search.py
│   └── show_hash.py
│
├── test_files/
│
├── hashes.txt
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
---

#  Usage

Run the program:


bash
python main.py
`

Follow the menu instructions.

---

#  Future Improvements

- Colored terminal output
- Logging system
- Graphical User Interface (GUI)
- Export hashes to JSON
- Support multiple hashing algorithms
- SQLite database support

---
#  Requirements

- Python 3.10 or newer
- No external libraries required

---

#  Author

Mohammad Taha Hemmati

---

#  Version

v1.0.0