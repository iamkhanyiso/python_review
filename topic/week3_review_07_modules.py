# week3_review_07_modules.py
# Topic: Modules
# YouthCode Off-Site | Cohort 2 | 2026

# A module is a file containing Python code you can import and reuse.

# --- math module ---
import math

print("Pi:              ", math.pi)
print("Square root 144: ", math.sqrt(144))
print("Ceiling of 4.2:  ", math.ceil(4.2))
print("Floor of 4.9:    ", math.floor(4.9))

# --- random module ---
import random

print("\nRandom number (1-10):", random.randint(1, 10))

trainees = ["Thabo", "Lerato", "Amara", "Sipho", "Kagiso"]
chosen = random.choice(trainees)
print(f"Random trainee selected: {chosen}")

# --- datetime module ---
import datetime

today = datetime.date.today()
print(f"\nToday's date: {today}")
print(f"Year: {today.year}, Month: {today.month}, Day: {today.day}")
