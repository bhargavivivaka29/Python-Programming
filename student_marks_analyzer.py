
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Needs Improvement"


def analyze_student(name, marks):
    total = sum(marks)
    average = total / len(marks)
    percentage = (total / (len(marks) * 100)) * 100

    print("\n--- STUDENT RESULT ---")
    print("Name:", name)
    print("Total Marks:", total)
    print("Average:", round(average, 2))
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", calculate_grade(percentage))


def get_valid_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))

            if not 0 <= mark <= 100:
                print("Error: Marks must be between 0 and 100.")
                continue

            return mark

        except ValueError:
            print("Error: Please enter a valid number.")


if __name__ == "__main__":
    student_name = input("Enter student name: ").strip()

    if not student_name:
        print("Error: Student name cannot be empty.")
    else:
        subjects = ["Python", "SQL", "Statistics", "Excel", "Power BI"]
        marks = []

        for subject in subjects:
            marks.append(get_valid_marks(subject))

        analyze_student(student_name, marks)
