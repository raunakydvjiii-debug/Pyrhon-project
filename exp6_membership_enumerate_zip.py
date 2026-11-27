"""E6 example: membership operators, enumerate() and zip()."""


def duplicate_roll(rolls, new_roll):
    """Return True if the roll number is already present."""
    target = str(new_roll).strip().upper()
    return any(str(roll).strip().upper() == target for roll in rolls)


def missing_rolls(register, rolls):
    """Return registered roll numbers that do not have a record."""
    recorded = {str(roll).strip().upper() for roll in rolls}
    return [roll for roll in register if str(roll).strip().upper() not in recorded]


def numbered_ranking(ranked):
    """Print ranking from 1 and return the formatted ranking lines."""
    lines = []
    for rank, result in enumerate(ranked, start=1):
        student = result.get("student", {})
        name = student.get("name", "Unknown")
        percentage = float(result.get("percentage", 0))
        grade = result.get("grade", "Not graded")
        line = f"  {rank}. {name:<14} {percentage:>6.2f}%  {grade}"
        print(line)
        lines.append(line)
    return lines


def parallel_report(names, percentages, grades):
    """Print and return aligned report rows; zip stops at the shortest list."""
    lines = []
    for name, percentage, grade in zip(names, percentages, grades):
        status = "PASS" if percentage >= 40 else "FAIL"
        line = f"  {name:<14} : {percentage:>6.2f} : {grade:<17} : {status}"
        print(line)
        lines.append(line)
    return lines
