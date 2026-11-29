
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


# Determine the student's pass or fail status.
def determine_status(grades):
    if calculate_average(grades) >= 75:
        return "PASSED"

    return "FAILED"


# Display the calculated grade report.
def display_results(grades):
    if not grades:
        print("\nNo grades available. Enter grades first.")
        return

    print("\n================================")
    print("       STUDENT GRADE REPORT")
    print("================================")
    print("Name: JOSHUA A. TAEZA")
    print("Section: IV-BSIT C")
    print(f"Grades: {grades}")
    print(f"Average: {calculate_average(grades):.2f}")
    print(f"Highest Grade: {get_highest(grades):.2f}")
    print(f"Lowest Grade: {get_lowest(grades):.2f}")
    print(f"Status: {determine_status(grades)}")
    print("================================")


# Main menu of the program.
def main():
    grades = []

    print("================================")
    print("    STUDENT GRADE CALCULATOR")
    print("================================")
    print("Name: JOSHUA A. TAEZA")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python")
    print("Activity: P1")

    while True:
        print("\n---------- MAIN MENU ----------")
        print("1. Enter Grades")
        print("2. View Results")
        print("3. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            grades = enter_grades()
            print("Grades recorded successfully.")

        elif choice == "2":
            display_results(grades)

        elif choice == "3":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid option. Please try again.")


# Start the program after defining all functions.
if __name__ == "__main__":
    main()


# Local and Global Variables:
# A local variable is created inside a function and belongs
# to that function's local scope.
# The grades variable inside main() is an example of a local variable.
# A global variable is defined outside functions at the module level.
# In this program, grades are passed as arguments instead of using
# global variables, making the functions more reusable.
