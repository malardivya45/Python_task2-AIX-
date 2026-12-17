# PERSONAL DIARY MANAGEMENT SYSTEM

Name:S.Malar Divya
Reg No:7376251CS279
Project Title:Personal Diary
Project Id:P21
## 1. Description

The Personal Diary Management System is a Python-based terminal application that allows users to write, save, view, search and delete personal diary entries.

It uses a Caesar cipher to encode diary text before saving it into a file.

## 2. How to Run the Program

1. Install Python on your computer.
2. Open the project folder in VS Code or a terminal.
3. Run the following command:

   `python main.py`

4. Enter the password when requested.

**Default Password:** diary123

## 3. Features Completed

1. Password login with a maximum of three attempts.
2. Add diary entries with date, title, mood and multiline text.
3. Caesar cipher encoding and decoding.
4. View entries by a specific date.
5. View entries between two dates.
6. View all diary entries.
7. Search entries using keywords without case sensitivity.
8. Delete entries after confirmation.
9. Display mood summary.
10. Store diary entries and settings in separate text files.
11. Change password and cipher shift.

## 4. Bonus Features

1. Date validation, including leap-year checking.
2. Automatic sorting of entries by date.
3. Multiline diary entry support using END.
4. Input validation for menu choices and text fields.
5. Handling of damaged diary records.

## 5. Files Used

- `main.py` – Contains the Python program.
- `diary.txt` – Stores encoded diary entries.
- `settings.txt` – Stores the encoded password and cipher shift.
- `README.txt` – Contains project information.
- `sample_run.txt` – Contains sample terminal output.

## 6. Known Problems

1. Caesar cipher is a basic encoding technique and does not provide real security.
2. The program works through the terminal only.
3. The diary files should be kept in the same folder as the Python program.

## 7. Technologies Used

- Python
- File Handling
- Object-Oriented Programming
- Caesar Cipher
- Text Files