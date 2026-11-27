"""E5 example: break, continue and pass."""


def find_student(students, roll):
    """Return the first matching student, stopping the loop with break."""
    target = str(roll).strip().upper()
    for student in students:
        current_roll = str(student.get("roll", "")).strip().upper()
        print("  Checking", current_roll)
        if current_roll == target:
            print("  Found it!", student.get("name", "Unknown"))
            return student
    print("  Student not found.")
    return None


def present_average(students, subject, absent=-1):
    """Average a subject's marks, skipping absentees marked with `absent`."""
    total, count = 0, 0
    for student in students:
        marks = student.get("marks", {})
        if subject not in marks:
            continue
        mark = marks[subject]
        if mark == absent:
            continue
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise TypeError(f"Invalid mark for {student.get('name', 'student')}")
        total += mark
        count += 1
    return round(total / count, 1) if count else None


def handle_choice(choice):
    """Handle a menu choice; 'edit' remains a deliberate future placeholder."""
    choice = str(choice).strip().lower()
    if choice == "edit":
        pass  # E5 demonstration: a placeholder does not perform an action.
        return "The edit feature is not implemented yet."
    return None
