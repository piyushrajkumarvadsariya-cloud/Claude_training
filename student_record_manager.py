"""
=============================================================
  Bug Fixing Lab: Student Record Manager
  -- Starter File (Contains 5 Bugs) --
=============================================================

BUGS PLANTED (DO NOT PEEK until instructed!):
  Bug 1 - TypeError        (Line ~55)
  Bug 2 - KeyError         (Line ~75)
  Bug 3 - ValueError       (Line ~95)
  Bug 4 - IndexError       (Line ~115)
  Bug 5 - FileNotFoundError(Line ~130)

Your mission: Use Claude Code to diagnose and fix each bug.
=============================================================
"""

import json
import os

DATA_FILE = "students.json"


# ─────────────────────────────────────────────
#  Helper: Load all records from file
# ─────────────────────────────────────────────
def load_students():
    """Read student records from JSON file."""
    with open(DATA_FILE, "r") as f:
        return json.load(f)


# ─────────────────────────────────────────────
#  Helper: Save all records to file
# ─────────────────────────────────────────────
def save_students(students):
    """Write student records to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=2)


# ─────────────────────────────────────────────
#  Feature 1: Add a new student
# ─────────────────────────────────────────────
def add_student(name, age, grade):
    """Add a student record. Age must be an integer."""
    students = load_students()

    # BUG 1 – TypeError
    # age arrives as a string from input(); adding it to an int fails.
    # The code below tries to compute a 'years until graduation' field.
    age = int(age)
    years_left = 18 - age

    new_student = {
        "name": name,
        "age": age,
        "grade": grade,
        "years_until_graduation": years_left
    }
    students.append(new_student)
    save_students(students)
    print(f"✅ Student '{name}' added successfully.")


# ─────────────────────────────────────────────
#  Feature 2: Look up a student's email
# ─────────────────────────────────────────────
def get_student_email(name):
    """Return the email address for a given student name."""
    students = load_students()

    for student in students:
        if student["name"] == name:
            # BUG 2 – KeyError
            # The JSON records store contact info under "contact_email",
            # but the code accesses a key that does not exist.
            return student["contact_email"]

    print(f"⚠️  Student '{name}' not found.")
    return None


# ─────────────────────────────────────────────
#  Feature 3: Update a student's grade
# ─────────────────────────────────────────────
def update_grade(name, new_grade):
    """Update grade; only letter grades A-F are accepted."""
    valid_grades = ["A", "B", "C", "D", "F"]
    students = load_students()

    # BUG 3 – ValueError
    # The check below raises ValueError for invalid input, but the
    # condition is inverted — it raises the error for VALID grades instead.
    if new_grade not in valid_grades:
        raise ValueError(f"Invalid grade '{new_grade}'. Must be one of {valid_grades}")

    for student in students:
        if student["name"] == name:
            student["grade"] = new_grade
            save_students(students)
            print(f"✅ Grade updated for '{name}'.")
            return

    print(f"⚠️  Student '{name}' not found.")


# ─────────────────────────────────────────────
#  Feature 4: Get the top-scoring student
# ─────────────────────────────────────────────
def get_top_student():
    """Return the student with the highest score."""
    students = load_students()

    if not students:
        print("⚠️  No students found.")
        return None

    # Sort students by score descending
    sorted_students = sorted(students, key=lambda s: s.get("score", 0), reverse=True)

    top = sorted_students[0]
    print(f"🏆 Top student: {top['name']} with score {top.get('score', 'N/A')}")
    return top


# ─────────────────────────────────────────────
#  Feature 6: Get all students with grade "A"
# ─────────────────────────────────────────────
def get_students_with_grade_a():
    """Return a list of students who have grade 'A'."""
    students = load_students()
    a_students = [s for s in students if s.get("grade") == "A"]

    if not a_students:
        print("⚠️  No students with grade 'A' found.")
        return []

    print(f"🌟 Students with grade 'A': {[s['name'] for s in a_students]}")
    return a_students


# ─────────────────────────────────────────────
#  Feature 5: Load a report from a backup file
# ─────────────────────────────────────────────
def load_report(filename):
    """Read and print a plain-text report file."""
    try:
        with open(filename, "r") as f:
            content = f.read()
        print(content)
        return content
    except FileNotFoundError:
        print(f"⚠️  File '{filename}' not found.")
        return None


# ─────────────────────────────────────────────
#  Demo: Run all features
# ─────────────────────────────────────────────
def main():
    # Create a fresh data file for the demo
    initial_data = [
        {"name": "Alice", "age": 17, "grade": "A", "score": 95, "contact_email": "alice@school.edu"},
        {"name": "Bob",   "age": 16, "grade": "B", "score": 82, "contact_email": "bob@school.edu"},
    ]
    save_students(initial_data)
    print("📂 Data file created.\n")

    print("── Test 1: Add student ──")
    add_student("Charlie", "15", "C")     # age passed as string → triggers Bug 1

    print("\n── Test 2: Get email ──")
    get_student_email("Alice")            # wrong key → triggers Bug 2

    print("\n── Test 3: Update grade ──")
    update_grade("Bob", "A")             # valid grade → triggers Bug 3 (inverted check)

    print("\n── Test 4: Top student ──")
    # Temporarily empty the file to expose Bug 4
    save_students([])
    get_top_student()                     # empty list → triggers Bug 4

    print("\n── Test 5: Load report ──")
    load_report("missing_report.txt")    # file doesn't exist → triggers Bug 5


if __name__ == "__main__":
    main()
