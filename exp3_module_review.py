"""E3 example: input, validation, operators and conditional statements."""

from analyzer import analyze_student
from project_config import ATTENDANCE_LIMIT, MAX_MARKS, WEAK_THRESHOLD


def _read_int(prompt, minimum=0, maximum=MAX_MARKS):
    """Keep asking until the user enters an integer in the required range."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Please enter a value from {minimum} to {maximum}.")


def quick_report():
    """Collect two marks and attendance, then print a short report card."""
    name = " ".join(input("Student name: ").strip().split())
    if not name:
        print("Student name cannot be empty.")
        return None

    attendance = _read_int("Attendance % (0-100): ")
    maths = _read_int("Maths mark (0-100): ")
    physics = _read_int("Physics mark (0-100): ")

    marks = {"Maths": maths, "Physics": physics}
    total, percentage, grade, weak = analyze_student(marks)
    print(f"{name}: total {total}/200, {percentage:.1f}% -> {grade}")
    if weak:
        print(f"  Weak subject(s): {', '.join(weak)} (below {WEAK_THRESHOLD})")
    if attendance < ATTENDANCE_LIMIT:
        print(f"  Low attendance: {attendance}% (limit {ATTENDANCE_LIMIT}%)")
    return grade


if __name__ == "__main__":
    quick_report()
