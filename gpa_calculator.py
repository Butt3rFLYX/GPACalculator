def calculate_gpa():
    num_courses = int(input("Enter number of courses: "))
    total_points = 0.0
    total_credits = 0.0
    letter_mapping = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0}
    for i in range(num_courses):
        grade = input(f"Enter letter grade for course {i+1}: ").strip().upper()
        credits = float(input(f"Enter credit hours for course {i+1}: "))
        points = letter_mapping.get(grade, 0.0)
        total_points += points * credits
        total_credits += credits
    if total_credits == 0:
        print("No credits entered.")
    else:
        gpa = total_points / total_credits
        print(f"Your GPA is {gpa:.2f}")

if __name__ == "__main__":
    calculate_gpa()
