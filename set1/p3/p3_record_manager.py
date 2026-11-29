
# Full Name: JOSHUA A. TAEZA
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P3 - Student Record Manager
# Date: November 28, 2026

# Store student names and unique identifiers.
students = []
unique_names = set()


# Add a new student.
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Student name cannot be empty.")
        return

    normalized_name = name.casefold()

    if normalized_name in unique_names:
        print("Error: Student already exists.")
        return

    students.append(name)
    unique_names.add(normalized_name)

    print(f"{name} added successfully.")


# Remove an existing student.
def remove_student():
    name = input("Enter student name to remove: ").strip()
    normalized_name = name.casefold()

    for student in students:
        if student.casefold() == normalized_name:
            students.remove(student)
            unique_names.remove(normalized_name)

            print(f"{student} removed successfully.")
            return

    print("Student not found.")


# Search using a complete or partial name.
def search_student():
    keyword = input("Enter name to search: ").strip().casefold()

    if not keyword:
        print("Please enter a search keyword.")
        return

    matches = [
        student for student in students
        if keyword in student.casefold()
    ]

    if matches:
        print("\nSEARCH RESULTS")

        for number, student in enumerate(
            sorted(matches, key=str.casefold), start=1
        ):
            print(f"{number}. {student}")

        print(f"Total matches: {len(matches)}")

    else:
        print("No matching student found.")


# Display students in alphabetical order.
def display_students():
    print("\n====================================")
    print("          STUDENT RECORDS")
    print("====================================")
    print("Prepared by: JOSHUA A. TAEZA")

    if not students:
        print("No students registered.")
    else:
        sorted_students = sorted(
            students, key=str.casefold
        )

        for number, student in enumerate(
            sorted_students, start=1
        ):
            print(f"{number}. {student}")

    print("------------------------------------")
    print(f"Total students: {len(students)}")
    print("====================================")


# Main menu of the program.
def main():
    while True:
        print("\n====================================")
        print("       STUDENT RECORD MANAGER")
        print("====================================")
        print("Name: JOSHUA A. TAEZA")
        print("Section: IV-BSIT C")
        print("Course: ELEC 4 - Python")
        print("Activity: P3")
        print("------------------------------------")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")
        print("------------------------------------")

        choice = input("Select an option: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            remove_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()


# Difference Between List and Set:
# A list is an ordered collection that can contain duplicate values.
# A set stores unique values and does not maintain a guaranteed order.
# In this program, the students list stores the original student names.
# The unique_names set prevents duplicate names regardless of capitalization.
# Using both collections makes managing student records more convenient.
