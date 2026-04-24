# week3_review_04_conditional_logic.py
# Topic: Conditional Logic
# YouthCode Off-Site | Cohort 2 | 2026

# Conditional logic lets your code make decisions.

score = 75

# Basic if / elif / else
if score >= 80:
    print("Distinction")
elif score >= 70:
    print("Merit")
elif score >= 50:
    print("Pass")
else:
    print("Below Pass Mark")

# Real-world example: checking submission status
submitted = True
on_time = False

if submitted and on_time:
    print("Submission received on time.")
elif submitted and not on_time:
    print("Submission received but marked late.")
else:
    print("No submission found.")

# Nested conditions
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Access granted.")
    else:
        print("Valid ID required.")
else:
    print("You must be 18 or older.")
