"""E7 example: integrated lists, dictionaries, sets, loops and functions."""

from analyzer import analyze_student
from project_config import ATTENDANCE_LIMIT, SUBJECTS


def clean_records(records):
    """Normalize record dictionaries and validate their subject marks."""
    clean = []
    for record in records:
        name = " ".join(str(record.get("name", "")).strip().split()).title()
        if not name:
            continue
        marks = record.get("marks", {})
        if isinstance(marks, (list, tuple)):
            if len(marks) != len(SUBJECTS):
                raise ValueError(f"{name}: expected {len(SUBJECTS)} subject marks")
            marks = dict(zip(SUBJECTS, marks))
        if not isinstance(marks, dict):
            raise TypeError(f"{name}: marks must be a dictionary or list")
        normalized_marks = {subject: marks.get(subject, 0) for subject in SUBJECTS}
        analyze_student(normalized_marks)  # validates marks
        attendance = record.get("attendance", 0)
        if isinstance(attendance, bool) or not isinstance(attendance, (int, float)) or not 0 <= attendance <= 100:
            raise ValueError(f"{name}: attendance must be between 0 and 100")
        clean.append({"name": name, "marks": normalized_marks, "attendance": attendance})
    return clean


def organise(clean):
    """Return subject -> marks lists and grade -> unique student-name sets."""
    marks_by_subject = {subject: [] for subject in SUBJECTS}
    names_by_grade = {}
    for record in clean:
        for subject, mark in record["marks"].items():
            marks_by_subject[subject].append(mark)
        grade = analyze_student(record["marks"])[2]
        names_by_grade.setdefault(grade, set()).add(record["name"])
    return marks_by_subject, names_by_grade


def flag_sets(clean):
    """Return (everyone, students with any weak mark, low-attendance students)."""
    everyone = {record["name"] for record in clean}
    weak = {
        record["name"] for record in clean
        if any(mark < 40 for mark in record["marks"].values())
    }
    low_attendance = {
        record["name"] for record in clean
        if record["attendance"] < ATTENDANCE_LIMIT
    }
    return everyone, weak, low_attendance
