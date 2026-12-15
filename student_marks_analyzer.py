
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


if __name__ == "__main__":
    student_name = input("Enter student name: ")

    marks = []
    for subject in ["Python", "SQL", "Statistics", "Excel", "Power BI"]:
        mark = float(input(f"Enter {subject} marks (0-100): "))

        if mark < 0 or mark > 100:
            print("Invalid marks. Enter a value from 0 to 100.")
            break

        marks.append(mark)

    if len(marks) == 5:
        analyze_student(student_name, marks)
