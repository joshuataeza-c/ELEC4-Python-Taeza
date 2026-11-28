
# Full Name: JOSHUA A. TAEZA
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P4 - Safe Menu Program
# Date: November 28, 2026


# Perform division with exception handling.
def divide_numbers():
    print("\n----- DIVISION CALCULATOR -----")

    try:
        numerator = float(input("Enter first number: "))
        denominator = float(input("Enter second number: "))

        result = numerator / denominator

    except ValueError:
        print("Error: Please enter valid numbers.")

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    else:
        print(f"Result: {numerator} / {denominator} = {result:.2f}")

    finally:
        print("Division operation completed.")


# Open and read a text file safely.
def open_file():
    print("\n----- FILE READER -----")

    filename = input("Enter filename: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: File not found.")

    except PermissionError:
        print("Error: Permission denied.")

    except (OSError, ValueError):
        print("Error: Unable to open the file.")

    except UnicodeError:
        print("Error: Unable to decode the file contents.")

    else:
        print("\nFile Contents:")
        print(content)

    finally:
        print("File operation completed.")


# Main menu of the program.
def main():
    while True:
        print("\n====================================")
        print("          SAFE MENU PROGRAM")
        print("====================================")
        print("Name: JOSHUA A. TAEZA")
        print("Section: IV-BSIT C")
        print("Course: ELEC 4 - Python")
        print("Activity: P4")
        print("------------------------------------")
        print("1. Divide Numbers")
        print("2. Open and Read File")
        print("3. Exit")
        print("------------------------------------")

        choice = input("Select an option: ").strip()

        if choice == "1":
            divide_numbers()

        elif choice == "2":
            open_file()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Error: Invalid menu option. Try again.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed safely.")
