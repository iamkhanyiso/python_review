# week3_review_02_variables.py
# Topic: Variables
# YouthCode Off-Site | Cohort 2 | 2026

# A variable stores a value so you can use it later.

# String variable
trainee_name = "Thabo Mokoena"

# Integer variable
age = 22

# Float variable
progress = 87.5

# Boolean variable
is_enrolled = True

# Printing variables
print(trainee_name)
print(age)
print(progress)
print(is_enrolled)

# Checking the type of a variable
print(type(trainee_name))   # <class 'str'>
print(type(age))            # <class 'int'>
print(type(progress))       # <class 'float'>
print(type(is_enrolled))    # <class 'bool'>

# Updating a variable
age = 23
print("Updated age:", age)

# Combining variables in a string (f-string)
print(f"Trainee: {trainee_name}, Age: {age}, Progress: {progress}%")
