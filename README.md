# Student Record Management System

A beginner-friendly Python CLI project for the **Functions, Files & Exception Handling** module.

## Features

- Create, read, search, update and delete student records (CRUD).
- Store records in JSON or CSV files.
- Validate names, ages, courses and email addresses.
- Search by student ID, name or course.
- Sort students alphabetically.
- Handle invalid input and file/JSON/CSV errors.

## Concepts covered

| Topic | Where it is used |
|---|---|
| Functions and parameters | `add_student()`, `update_student()`, `load_students()` |
| Return values | CRUD functions return lists, booleans or search results |
| Lambda | `sort_students()` |
| List comprehensions | `get_next_id()`, `search_students()`, `delete_student()` |
| CSV handling | `csv.DictReader`, `csv.DictWriter` |
| JSON handling | `json.load`, `json.dump` |
| Exception handling | `try`, `except`, `finally`, `raise` |
| Virtual environment | Setup commands below |

## Requirements

- Python 3.8 or newer
- No external Python packages are required.

## Run the project

### 1. Download or clone this repository

```bash
git clone https://github.com/YOUR-USERNAME/student-record-management-system.git
cd student-record-management-system
```

### 2. Create a virtual environment

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Run the application

```bash
python main.py
```

Choose JSON or CSV when prompted. The application creates a `data/` folder and the required file automatically.

## Menu operations

1. Add student
2. View all students
3. Search student
4. Update student
5. Delete student
6. Sort students by name
7. Switch CSV/JSON storage
8. Exit

**Important:** CSV and JSON are separate storage files. Switching formats loads the records from the selected file; it does not automatically migrate records between files.

## Example student data

```json
[
    {
        "student_id": "1",
        "name": "Aarav Sharma",
        "age": "20",
        "course": "Computer Engineering",
        "email": "aarav@example.com"
    }
]
```

## Suggested GitHub repository description

A Python-based Student Record Management System demonstrating CRUD operations, functions, lambda expressions, list comprehensions, CSV/JSON file handling, input validation and exception handling.

## Suggested LinkedIn post

I have completed a Python project: **Student Record Management System**.

This project helped me practise:
- Python functions, parameters and return values
- Lambda functions and list comprehensions
- CSV and JSON file handling
- Exception handling and input validation
- CRUD operations (Create, Read, Update and Delete)

I also learned how to organize a Python project and use a virtual environment.

#Python #PythonProgramming #LearningByDoing #StudentProject #CodomaxDigitalSolutions

## Author

Add your name and GitHub profile details here before publishing.
