"""
Student Record Management System
Module: Functions, Files & Exception Handling

Features:
- Create, view, search, update and delete student records
- Store records in CSV or JSON format
- Uses functions, parameters, return values, lambda and list comprehensions
- Includes input validation and exception handling
"""

import csv
import json
from pathlib import Path

DATA_DIR = Path("data")
CSV_FILE = DATA_DIR / "students.csv"
JSON_FILE = DATA_DIR / "students.json"
FIELDS = ["student_id", "name", "age", "course", "email"]


def ensure_data_files():
    """Create the data directory and empty data files when needed."""
    DATA_DIR.mkdir(exist_ok=True)
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
    if not JSON_FILE.exists():
        JSON_FILE.write_text("[]", encoding="utf-8")


def load_students(storage_format="json"):
    """Load student records from CSV or JSON and return a list of dictionaries."""
    ensure_data_files()
    try:
        if storage_format.lower() == "csv":
            with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        if storage_format.lower() == "json":
            with JSON_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        raise ValueError("Storage format must be 'csv' or 'json'.")
    except (OSError, json.JSONDecodeError, csv.Error) as error:
        print(f"Error loading records: {error}")
        return []
    finally:
        # finally runs whether loading succeeds or an exception occurs.
        pass


def save_students(students, storage_format="json"):
    """Save all student records to the selected file format."""
    ensure_data_files()
    try:
        if storage_format.lower() == "csv":
            with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(students)
        elif storage_format.lower() == "json":
            with JSON_FILE.open("w", encoding="utf-8") as file:
                json.dump(students, file, indent=4)
        else:
            raise ValueError("Storage format must be 'csv' or 'json'.")
        return True
    except (OSError, csv.Error, TypeError) as error:
        print(f"Error saving records: {error}")
        return False
    finally:
        # This block always executes after the save attempt.
        pass


def get_next_id(students):
    """Generate the next numeric student ID."""
    numeric_ids = [int(s["student_id"]) for s in students
                   if str(s.get("student_id", "")).isdigit()]
    return str(max(numeric_ids, default=0) + 1)


def validate_student(name, age, course, email):
    """Validate student fields; raise ValueError when input is invalid."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    if not age.isdigit() or not 1 <= int(age) <= 120:
        raise ValueError("Age must be a number between 1 and 120.")
    if not course.strip():
        raise ValueError("Course cannot be empty.")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please enter a valid email address.")
    return True


def add_student(students, name, age, course, email):
    """Create a student record and return the updated list."""
    validate_student(name, age, course, email)
    student = {
        "student_id": get_next_id(students),
        "name": name.strip(),
        "age": str(int(age)),
        "course": course.strip(),
        "email": email.strip()
    }
    students.append(student)
    return students


def display_students(students):
    """Display all records in a readable table."""
    if not students:
        print("\nNo student records found.")
        return
    print("\n" + "-" * 83)
    print(f"{'ID':<6}{'NAME':<22}{'AGE':<8}{'COURSE':<22}{'EMAIL'}")
    print("-" * 83)
    for student in students:
        print(f"{student.get('student_id', ''):<6}"
              f"{student.get('name', ''):<22}"
              f"{student.get('age', ''):<8}"
              f"{student.get('course', ''):<22}"
              f"{student.get('email', '')}")
    print("-" * 83)


def search_students(students, keyword):
    """Find students whose name, ID or course matches a keyword."""
    keyword = keyword.lower().strip()
    return [
        student for student in students
        if keyword in student.get("name", "").lower()
        or keyword in student.get("student_id", "").lower()
        or keyword in student.get("course", "").lower()
    ]


def update_student(students, student_id, name, age, course, email):
    """Update a record by ID and return True if the record was found."""
    for student in students:
        if student.get("student_id") == student_id:
            validate_student(name, age, course, email)
            student.update({
                "name": name.strip(),
                "age": str(int(age)),
                "course": course.strip(),
                "email": email.strip()
            })
            return True
    return False


def delete_student(students, student_id):
    """Delete a record by ID and return True if it existed."""
    original_count = len(students)
    students[:] = [s for s in students if s.get("student_id") != student_id]
    return len(students) < original_count


def sort_students(students):
    """Return students sorted alphabetically using a lambda function."""
    return sorted(students, key=lambda student: student.get("name", "").lower())


def choose_format():
    """Ask the user which file format to use."""
    while True:
        choice = input("Choose storage format (1 = JSON, 2 = CSV): ").strip()
        if choice == "1":
            return "json"
        if choice == "2":
            return "csv"
        print("Invalid choice. Enter 1 or 2.")


def get_student_details():
    """Collect and validate student details from the user."""
    name = input("Student name: ")
    age = input("Age: ")
    course = input("Course: ")
    email = input("Email: ")
    validate_student(name, age, course, email)
    return name, age, course, email


def main():
    """Run the menu-driven Student Record Management System."""
    ensure_data_files()
    storage_format = choose_format()
    students = load_students(storage_format)

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Sort students by name")
        print("7. Switch CSV/JSON storage")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        try:
            if choice == "1":
                details = get_student_details()
                add_student(students, *details)
                if save_students(students, storage_format):
                    print("Student added successfully.")

            elif choice == "2":
                display_students(students)

            elif choice == "3":
                keyword = input("Enter student ID, name or course: ")
                display_students(search_students(students, keyword))

            elif choice == "4":
                student_id = input("Enter student ID to update: ").strip()
                details = get_student_details()
                if update_student(students, student_id, *details):
                    save_students(students, storage_format)
                    print("Student updated successfully.")
                else:
                    print("Student ID not found.")

            elif choice == "5":
                student_id = input("Enter student ID to delete: ").strip()
                if delete_student(students, student_id):
                    save_students(students, storage_format)
                    print("Student deleted successfully.")
                else:
                    print("Student ID not found.")

            elif choice == "6":
                display_students(sort_students(students))

            elif choice == "7":
                storage_format = "csv" if storage_format == "json" else "json"
                students = load_students(storage_format)
                print(f"Switched to {storage_format.upper()} storage.")
                print("Note: CSV and JSON files are separate. Records are not automatically copied.")

            elif choice == "8":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid menu choice. Please enter 1 to 8.")

        except ValueError as error:
            print(f"Input error: {error}")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            break
        except Exception as error:
            print(f"Unexpected error: {error}")
            print("Tip: Check the input and data files, then try again.")


if __name__ == "__main__":
    main()
