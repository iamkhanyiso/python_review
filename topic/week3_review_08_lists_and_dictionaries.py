# week3_review_08_lists_and_dictionaries.py
# Topic: Lists and Dictionaries
# YouthCode Off-Site | Cohort 2 | 2026

# --- LISTS ---
# A list stores multiple items in a single variable.

trainees = ["Thabo", "Lerato", "Amara", "Sipho", "Kagiso"]

print("All trainees:", trainees)
print("First trainee:", trainees[0])
print("Last trainee: ", trainees[-1])
print("Total count:  ", len(trainees))

# Adding and removing
trainees.append("Zanele")
print("\nAfter append:", trainees)

trainees.remove("Sipho")
print("After remove:", trainees)

# Slicing
print("First three:", trainees[:3])

# --- DICTIONARIES ---
# A dictionary stores data in key-value pairs.

trainee_profile = {
    "name": "Thabo Mokoena",
    "age": 22,
    "course": "Frontend Web Development",
    "enrolled": True
}

print("\nName:    ", trainee_profile["name"])
print("Course:  ", trainee_profile["course"])
print("Enrolled:", trainee_profile["enrolled"])

# Updating a value
trainee_profile["age"] = 23
print("Updated age:", trainee_profile["age"])

# Adding a new key
trainee_profile["city"] = "Cape Town"
print("City added:", trainee_profile["city"])

# Looping through a dictionary
print("\n-- All profile fields --")
for key, value in trainee_profile.items():
    print(f"{key}: {value}")
