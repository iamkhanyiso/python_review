# week3_review_03_operators.py
# Topic: Operators
# YouthCode Off-Site | Cohort 2 | 2026

# --- Arithmetic Operators ---
a = 20
b = 6

print("Addition:      ", a + b)   # 26
print("Subtraction:   ", a - b)   # 14
print("Multiplication:", a * b)   # 120
print("Division:      ", a / b)   # 3.333...
print("Floor Division:", a // b)  # 3
print("Modulus:       ", a % b)   # 2
print("Exponent:      ", a ** 2)  # 400

# --- Comparison Operators ---
print("\n-- Comparisons --")
print(10 > 5)    # True
print(10 < 5)    # False
print(10 == 10)  # True
print(10 != 5)   # True
print(10 >= 10)  # True
print(10 <= 9)   # False

# --- Logical Operators ---
print("\n-- Logical Operators --")
print(True and False)   # False
print(True or False)    # True
print(not True)         # False

# --- Assignment Operators ---
score = 100
score += 10
print("\nScore after += 10:", score)  # 110
score -= 5
print("Score after -= 5:", score)    # 105
