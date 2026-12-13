# 3
# bool_practice.py
#####################

# Read a number from the user. Print
# whether it is positive, negative, or
# zero, and whether it is even or odd.
# Use boolean expressions and
# comparisons.

num1 = int(input("Please enter the number: "))
print("Positive", num1 > 0)
print("Negative", num1 < 0)
print("Equals 0", num1 == 0)
print("Even", num1 % 2 == 0)
print("Odd", num1 % 2 != 0)
