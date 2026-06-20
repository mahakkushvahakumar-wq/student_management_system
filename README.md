# Student Management System using SQLite

A Python program to manage student records in a SQLite database.

## Features

- **Add Student**: Add new student records with ID, Name, Branch, and City
- **View All Students**: Display all student records in a formatted table
- **Search Student**: Search for a student by their ID
- **Update Student**: Modify existing student information
- **Delete Student**: Remove student records from the database

## Installation

1. Make sure you have Python 3.x installed
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the program:
```bash
python student_db.py
```

The program provides an interactive menu to:
1. Add a new student
2. View all students
3. Search by student ID
4. Update student details
5. Delete a student record
6. Exit

## Database Schema

The program creates a SQLite database with the following table structure:

```
students table:
- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- name (TEXT NOT NULL)
- branch (TEXT NOT NULL)
- city (TEXT NOT NULL)
```

## Example Usage

```
Enter student name: John Doe
Enter branch: Computer Science
Enter city: New York

✓ Student 'John Doe' added successfully! (ID: 1)
```

## Files

- `student_db.py` - Main program file
- `student_records.db` - SQLite database (created automatically on first run)
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Notes

- The database is automatically created on the first run
- Student IDs are automatically generated
- All fields (name, branch, city) are required when adding a new student
- When updating, you can leave fields blank to keep existing values
