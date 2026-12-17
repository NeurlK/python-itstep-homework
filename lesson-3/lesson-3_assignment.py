# Task 1: Clean Up a Name
# Ask for a first name and last name, then print the cleaned result.


# YOUR PROGRAM SHOULD
# 1. Use input()
# 2. Remove outside spaces
# 3. Capitalize both names
# 4. Print the cleaned name

first_name = input("First name: ")
last_name = input("Last name: ")

# remove outside spaces and capitalize
first_name = first_name.strip().capitalize()
last_name = last_name.strip().capitalize()
print(first_name, last_name)


# Task 2: Work with Text
# Given: text = "My favorite thing is Python"

text = "My favorite thing is Python"
# Change 'thing' to 'language' and print the result.
# Locate the index of the word 'Python' and print it.
# Extract and print everything from index 12 to the end.

text = text.replace("thing", "language")
# print(text, text.index("Python"), text[12:], sep="\n")
print(text)
print(text.index("Python"))
print(text[12:])

# Task 3: Build a Workspace Message
# Ask for a name and company, then format a friendly message with an f-string.
# Hello Alice, your workspace  is Meta.

name = input("What is your name?: ")
company_name = input("What is your company?: ")
name, company_name = name.strip().capitalize(), company_name.strip().capitalize()
output = f"Hello {name}, your workspace is {company_name}"
print(output)
