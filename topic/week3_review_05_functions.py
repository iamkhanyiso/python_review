# week3_review_05_functions.py
# Topic: Functions
# YouthCode Off-Site | Cohort 2 | 2026

# A function is a reusable block of code that performs a specific task.

# Defining a basic function
def greet_trainee():
    print("Good day! Welcome to the Python review session.")

# Calling the function
greet_trainee()

# Function with a parameter
def greet_by_name(name):
    print(f"Good day, {name}! Great to have you here.")

greet_by_name("Thabo")
greet_by_name("Lerato")

# Function with a return value
def calculate_average(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    average = total / 3
    return average

result = calculate_average(80, 72, 91)
print(f"Average score: {result:.1f}%")

# Function with a default parameter
def display_status(name, status="Enrolled"):
    print(f"{name} -- Status: {status}")

display_status("Amara")
display_status("Sipho", "Completed")
