# week3_review_06_loops.py
# Topic: Loops
# YouthCode Off-Site | Cohort 2 | 2026

# Loops repeat a block of code multiple times.

# --- for loop ---
print("-- for loop: counting --")
for i in range(1, 6):
    print(f"Week {i}")

# Looping through a list
trainees = ["Thabo", "Lerato", "Amara", "Sipho", "Kagiso"]

print("\n-- for loop: trainee list --")
for trainee in trainees:
    print(f"Hello, {trainee}!")

# --- while loop ---
print("\n-- while loop --")
attempts = 1
while attempts <= 3:
    print(f"Attempt {attempts} of 3")
    attempts += 1

# --- break and continue ---
print("\n-- break example --")
for i in range(1, 10):
    if i == 5:
        print("Stopping at 5")
        break
    print(i)

print("\n-- continue example --")
for i in range(1, 8):
    if i == 4:
        continue
    print(i)
