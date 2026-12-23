SUBJECTS = ["Math", "Science", "English", "Computer", "S.St"]
PASS_MARK = 40


def calculate_total(marks):
    """Return the sum of all subject marks."""
    return sum(marks.values())


def calculate_average(marks):
    """Return the average mark rounded to 2 decimal places."""
    if not marks:
        return 0.0
    return round(calculate_total(marks) / len(marks), 2)


def get_status(marks):
    """Return 'Pass' only if every subject meets PASS_MARK, else 'Fail'."""
    for score in marks.values():
        if score < PASS_MARK:
            return "Fail"
    return "Pass"


def get_grade(average, status):
    """Return letter grade based on average marks, or 'F' if the student failed."""
    if status == "Fail":
        return "F"
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def get_valid_mark(subject):
    """Prompt until the user enters a valid numeric mark between 0 and 100."""
    while True:
        raw_input = input(f"  Enter marks for {subject} (0-100): ").strip()
        try:
            mark = float(raw_input)
            if 0 <= mark <= 100:
                return mark
            print("  Invalid range! Please enter a value between 0 and 100.")
        except ValueError:
            print("  Invalid input! Please enter a valid number.")


def collect_students():
    """Collect names and subject marks for one or more students."""
    students = []

    while True:
        name = input("\nEnter student name (or press Enter to finish): ").strip()
        if not name:
            if not students:
                print("Please add at least one student before finishing.")
                continue
            break

        marks = {}
        print(f"Entering marks for {name}:")
        for subject in SUBJECTS:
            marks[subject] = get_valid_mark(subject)

        students.append({"name": name, "marks": marks})
        print(f"Saved marks for {name}.")

    return students


def generate_report(students):
    """Display individual student reports and an overall class summary."""
    print("\n" + "=" * 65)
    print("               STUDENT PERFORMANCE REPORT")
    print("=" * 65)

    class_totals = []
    pass_count = 0
    topper_name = ""
    highest_avg = -1.0

    for student in students:
        name = student["name"]
        marks = student["marks"]

        total = calculate_total(marks)
        avg = calculate_average(marks)
        status = get_status(marks)
        grade = get_grade(avg, status)

        class_totals.append(avg)
        if status == "Pass":
            pass_count += 1
        if avg > highest_avg:
            highest_avg = avg
            topper_name = name

        print(f"\nStudent : {name}")
        marks_line = " | ".join(f"{subj}: {score:g}" for subj, score in marks.items())
        print(f"Marks   : {marks_line}")
        print(f"Total   : {total:g} / {len(SUBJECTS) * 100}")
        print(f"Average : {avg:.2f}% | Grade: {grade} | Status: {status}")
        print("-" * 65)

    class_avg = round(sum(class_totals) / len(class_totals), 2)
    fail_count = len(students) - pass_count

    print("\n" + "=" * 65)
    print("                     CLASS SUMMARY")
    print("=" * 65)
    print(f"Total Students : {len(students)}")
    print(f"Class Average  : {class_avg:.2f}%")
    print(f"Passed         : {pass_count}")
    print(f"Failed         : {fail_count}")
    print(f"Top Performer  : {topper_name} ({highest_avg:.2f}%)")
    print("=" * 65)


if __name__ == "__main__":
    print("=== Student Grade Analyzer ===")
    all_students = collect_students()
    generate_report(all_students)