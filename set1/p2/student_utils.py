
# Full Name: JOSHUA A. TAEZA
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P2 - Custom Module
# Date: November 28, 2026


# Calculate the average grade.
def calculate_average(grades):
    return sum(grades) / len(grades)


# Determine the passing status.
def determine_status(grades):
    average = calculate_average(grades)

    if average >= 75:
        return "PASSED"

    return "FAILED"


# Return the highest grade.
def get_highest(grades):
    return max(grades)


# Return the lowest grade.
def get_lowest(grades):
    return min(grades)