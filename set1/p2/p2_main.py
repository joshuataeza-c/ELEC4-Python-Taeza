
# Full Name: JOSHUA A. TAEZA
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P2 - Custom Module
# Date: November 28, 2026

# Import the custom module.
import student_utils

# Import selected functions.
from student_utils import get_highest, get_lowest

# Import a built-in Python module.
from datetime import datetime


# Accept and validate grades.
def collect_grades():
    grades = []

    while True:
        try:
            count = int(input("Number of subjects: "))

            if count > 0:
                break

            print("Enter at least one subject.")

        except ValueError:
            print("Please enter a valid whole number.")

    for number in range(1, count + 1):
        while True:
            try:
                grade = float(input(f"Subject {number} grade: "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break

                print("Grade must be between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a number.")

    return grades


# Generate the student grade report.
def main():
    print("========================================")
    print("          STUDENT GRADE ANALYZER")
    print("========================================")
    print("Name: JOSHUA A. TAEZA")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P2")
    print("----------------------------------------")

    student_name = input("Enter student name: ").strip()
    grades = collect_grades()

    # Use functions from the custom module.
    average = student_utils.calculate_average(grades)
    status = student_utils.determine_status(grades)
    highest = get_highest(grades)
    lowest = get_lowest(grades)

    # Generate the current date and time.
    report_date = datetime.now().strftime(
        "%B %d, %Y | %I:%M:%S %p"
    )

    print("\n========================================")
    print("             GRADE REPORT")
    print("========================================")
    print("Prepared by: JOSHUA A. TAEZA")
    print(f"Student Name: {student_name}")
    print(f"Date Generated: {report_date}")
    print(f"Number of Subjects: {len(grades)}")
    print(f"Grades: {grades}")
    print("----------------------------------------")
    print(f"Average Grade: {average:.2f}")
    print(f"Highest Grade: {highest:.2f}")
    print(f"Lowest Grade: {lowest:.2f}")
    print(f"Status: {status}")
    print("========================================")


if __name__ == "__main__":
    main()
