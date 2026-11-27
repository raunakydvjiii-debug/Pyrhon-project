"""Student marks analysis helpers."""

from project_config import WEAK_THRESHOLD


def analyze_student(marks, max_marks=100):
    """Return (total, percentage, grade, weak_subjects).

    Empty marks are treated as 0% rather than causing division by zero.
    Marks must be numeric and between 0 and max_marks.
    """
    if not isinstance(marks, dict):
        raise TypeError("marks must be a dictionary of subject names and marks")
    if max_marks <= 0:
        raise ValueError("max_marks must be greater than zero")

    for subject, mark in marks.items():
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise TypeError(f"Mark for {subject!r} must be a number")
        if not 0 <= mark <= max_marks:
            raise ValueError(f"Mark for {subject!r} must be between 0 and {max_marks}")

    total = sum(marks.values())
    maximum = len(marks) * max_marks
    percentage = (total / maximum) * 100 if maximum else 0.0

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "Needs Improvement"

    weak = [subject for subject, mark in marks.items() if mark < WEAK_THRESHOLD]
    return total, percentage, grade, weak
