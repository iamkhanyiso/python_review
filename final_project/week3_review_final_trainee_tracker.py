# week3_review_final_trainee_tracker.py
# Final Review Project: Trainee Progress Tracker
# YouthCode Off-Site | Cohort 2 | 2026
#
# This programme combines all 8 topics covered this week:
# Introduction, Variables, Operators, Conditional Logic,
# Functions, Loops, Modules, Lists and Dictionaries

import math
import datetime
import random

# --- VARIABLES & LISTS & DICTIONARIES ---
programme_name = "YouthCode Off-Site"
cohort = "Cohort 2"
start_date = datetime.date(2026, 4, 13)
today = datetime.date.today()
days_running = (today - start_date).days

trainees = [
    {"name": "Thabo Mokoena",  "scores": [78, 85, 90]},
    {"name": "Lerato Dlamini", "scores": [92, 88, 95]},
    {"name": "Amara Nkosi",    "scores": [60, 70, 65]},
    {"name": "Sipho Khumalo",  "scores": [45, 55, 50]},
    {"name": "Kagiso Sithole", "scores": [80, 76, 83]},
]

# --- FUNCTIONS ---
def calculate_average(scores):
    total = sum(scores)
    return total / len(scores)

def get_grade(average):
    if average >= 80:
        return "Distinction"
    elif average >= 70:
        return "Merit"
    elif average >= 50:
        return "Pass"
    else:
        return "Below Pass Mark"

def display_report(trainee):
    name = trainee["name"]
    scores = trainee["scores"]
    average = calculate_average(scores)
    grade = get_grade(average)
    highest = max(scores)
    lowest = min(scores)
    spread = highest - lowest
    print(f"  Trainee:  {name}")
    print(f"  Scores:   {scores}")
    print(f"  Average:  {average:.1f}%")
    print(f"  Grade:    {grade}")
    print(f"  Highest:  {highest}  |  Lowest: {lowest}  |  Spread: {spread}")
    print()

# --- MODULES ---
print("=" * 52)
print(f"  {programme_name} | {cohort}")
print(f"  Trainee Progress Report")
print(f"  Generated: {today}  |  Day {days_running} of programme")
print("=" * 52)
print()

# --- LOOPS & CONDITIONAL LOGIC ---
passing = []
at_risk = []

for trainee in trainees:
    average = calculate_average(trainee["scores"])
    if average >= 50:
        passing.append(trainee["name"])
    else:
        at_risk.append(trainee["name"])
    display_report(trainee)

# --- OPERATORS ---
total_trainees = len(trainees)
pass_rate = (len(passing) / total_trainees) * 100
cohort_scores = [s for t in trainees for s in t["scores"]]
cohort_average = calculate_average(cohort_scores)
highest_overall = max(cohort_scores)
lowest_overall = min(cohort_scores)

print("=" * 52)
print("  COHORT SUMMARY")
print("=" * 52)
print(f"  Total trainees:   {total_trainees}")
print(f"  Passing:          {len(passing)} ({pass_rate:.0f}%)")
print(f"  At risk:          {len(at_risk)}")
print(f"  Cohort average:   {cohort_average:.1f}%")
print(f"  Highest score:    {highest_overall}")
print(f"  Lowest score:     {lowest_overall}")
print(f"  Score range:      {highest_overall - lowest_overall} points")
print()

if len(at_risk) > 0:
    print("  AT RISK TRAINEES:")
    for name in at_risk:
        print(f"    - {name}")
else:
    print("  All trainees are on track.")

print()
star = random.choice(passing) if passing else "N/A"
print(f"  Star of the week: {star}")
print("=" * 52)
