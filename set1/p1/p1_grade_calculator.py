# Full Name: JOSHUA A. TAEZA
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P1 - Student Grade Calculator
# Date: November 28, 2026

# Accept and validate student grades.
def enter_grades():
    grades = []

    while True:
        try:
            count = int(input("How many grades? "))

            if count > 0:
                break

            print("Enter a number greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")

    for number in range(1, count + 1):
        while True:
            try:
                grade = float(input(f"Enter grade {number}: "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break

                print("Grade must be from 0 to 100.")

            except ValueError:
                print("Invalid input. Enter a number.")

    return grades


# Compute the average grade.
def calculate_average(grades):
    return sum(grades) / len(grades)


# Find the highest grade.
def get_highest(grades):
    return max(grades)


# Find the lowest grade.
def get_lowest(grades):
    return min(grades)


# Determine the student's status.
def determine_status(grades):
    if calculate_average(grades) >= 75:
        return "PASSED"

    return "FAILED"