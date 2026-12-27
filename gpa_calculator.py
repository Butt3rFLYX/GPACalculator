import math

# Common 4.0 scale. Schools differ, so change the values here if yours uses others.
GRADE_POINTS = {
    'A+': 4.0, 'A': 4.0, 'A-': 3.7,
    'B+': 3.3, 'B': 3.0, 'B-': 2.7,
    'C+': 2.3, 'C': 2.0, 'C-': 1.7,
    'D+': 1.3, 'D': 1.0, 'D-': 0.7,
    'F': 0.0,
}


def compute_gpa(courses):
    """
    Return the credit-weighted GPA for a list of (letter_grade, credit_hours) pairs.
    Returns None if the total number of credit hours is 0.
    Raises ValueError for an unknown letter grade or invalid credit hours.
    """
    total_points = 0.0
    total_credits = 0.0
    for grade, credits in courses:
        grade = grade.strip().upper()
        if grade not in GRADE_POINTS:
            raise ValueError(f"Unknown letter grade: {grade!r}")
        if not math.isfinite(credits) or credits < 0:
            raise ValueError("Credit hours must be a number of 0 or more.")
        total_points += GRADE_POINTS[grade] * credits
        total_credits += credits
    if total_credits == 0:
        return None
    return total_points / total_credits


def ask_course_count():
    while True:
        text = input("Enter number of courses: ").strip()
        try:
            count = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if count < 0:
            print("The number of courses cannot be negative.")
            continue
        return count


def ask_grade(course_number):
    while True:
        grade = input(f"Enter letter grade for course {course_number}: ").strip().upper()
        if grade in GRADE_POINTS:
            return grade
        print("Please enter one of: " + ", ".join(GRADE_POINTS))


def ask_credits(course_number):
    while True:
        text = input(f"Enter credit hours for course {course_number}: ").strip()
        try:
            credits = float(text)
        except ValueError:
            print("Please enter a number, for example 3 or 1.5.")
            continue
        if not math.isfinite(credits) or credits < 0:
            print("Credit hours must be a number of 0 or more.")
            continue
        return credits


def calculate_gpa():
    num_courses = ask_course_count()
    courses = []
    for i in range(num_courses):
        grade = ask_grade(i + 1)
        credits = ask_credits(i + 1)
        courses.append((grade, credits))
    gpa = compute_gpa(courses)
    if gpa is None:
        print("No credits entered.")
    else:
        print(f"Your GPA is {gpa:.2f}")


if __name__ == "__main__":
    try:
        calculate_gpa()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
