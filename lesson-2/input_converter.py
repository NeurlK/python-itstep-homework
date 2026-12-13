# 2
# input_converter.py
#######################

# Ask the user for their birth year
# using input(). Cast it to int,
# subtract from 2026, and print their
# approximate age.

date_of_birth = int(input("What is your birth year?: "))
current_year = 2026
approximate_age = current_year - date_of_birth
print("You are", approximate_age, "years old")
