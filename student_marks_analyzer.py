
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
    return "Needs Improvement"


def get_valid_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def analyze_student(name):
    subjects = ["Python", "SQL", "Statistics", "Excel", "Power BI"]
    marks = [get_valid_marks(subject) for subject in subjects]

    total = sum(marks)
    average = total / len(marks)
    percentage = average

    return {
        "name": name,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": calculate_grade(percentage)
    }


def display_results(results):
    print("\n===== STUDENT RESULTS =====")
    for result in results:
        print(f"\nName: {result['name']}")
        print(f"Total: {result['total']}")
        print(f"Average: {result['average']:.2f}")
        print(f"Percentage: {result['percentage']:.2f}%")
        print(f"Grade: {result['grade']}")


if __name__ == "__main__":
    students = []

    while True:
        print("\n===== STUDENT MARKS ANALYZER =====")
        print("1. Add Student")
        print("2. View All Results")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter student name: ").strip()
            if name:
                students.append(analyze_student(name))
                print("Student result added successfully!")
            else:
                print("Name cannot be empty.")

        elif choice == "2":
            if students:
                display_results(students)
            else:
                print("No student records available.")

        elif choice == "3":
            print("Thank you for using Student Marks Analyzer!")
            break

        else:
            print("Invalid choice. Select 1, 2 or 3.")
