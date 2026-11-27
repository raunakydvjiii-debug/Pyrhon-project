"""Small demonstration that connects the E3-E7 example modules."""

from analyzer import analyze_student
from exp4_strings import clean_name, make_username, valid_roll, search_names
from exp5_loop_control import find_student, present_average
from exp6_membership_enumerate_zip import duplicate_roll, missing_rolls, numbered_ranking, parallel_report
from exp7_collections import clean_records, organise, flag_sets
from project_config import SUBJECTS


def main():
    sample_records = [
        {"name": "  meera  sharma ", "marks": [88, 92], "attendance": 90, "roll": "A101"},
        {"name": "arjun singh", "marks": [72, 35], "attendance": 68, "roll": "A102"},
        {"name": "zoya khan", "marks": [95, 89], "attendance": 82, "roll": "A103"},
    ]
    students = clean_records(sample_records)
    print("Cleaned names:", [student["name"] for student in students])
    print("Username:", make_username(clean_name("  Kabir   Singh ")))
    print("Valid roll A104:", valid_roll("A104"))
    print("Search 'zo':", search_names("zo", [s["name"] for s in students]))
    print("Duplicate A102:", duplicate_roll([s["roll"] for s in sample_records], "a102"))
    print("Missing rolls:", missing_rolls(["A101", "A102", "A103", "A104"], ["A101", "A103"]))

    print("\nSubject analysis:")
    for student in students:
        total, percentage, grade, weak = analyze_student(student["marks"])
        print(f"{student['name']}: {total}, {percentage:.1f}%, {grade}, weak={weak}")

    print("\nAverage Maths mark:", present_average(
        [{"marks": {"Maths": 80}}, {"marks": {"Maths": -1}}, {"marks": {"Maths": 60}}],
        "Maths",
    ))
    print("Found student:", find_student(sample_records, "A102")["name"])

    marks_by_subject, names_by_grade = organise(students)
    everyone, weak, low_attendance = flag_sets(students)
    print("\nMarks by subject:", marks_by_subject)
    print("Names by grade:", {grade: sorted(names) for grade, names in names_by_grade.items()})
    print("Flags:", {"everyone": sorted(everyone), "weak": sorted(weak), "low attendance": sorted(low_attendance)})

    ranked = []
    for student in students:
        _, percentage, grade, _ = analyze_student(student["marks"])
        ranked.append({"student": student, "percentage": percentage, "grade": grade})
    ranked.sort(key=lambda item: item["percentage"], reverse=True)
    print("\nRanking:")
    numbered_ranking(ranked)
    print("\nParallel report:")
    parallel_report([r["student"]["name"] for r in ranked],
                    [r["percentage"] for r in ranked],
                    [r["grade"] for r in ranked])


if __name__ == "__main__":
    main()
