# Program: Random Password Generator

import random
import string
# asking user for requirements
length = int(input("Enter password length: "))
include_upper = input("Include uppercase letters? (y/n): ")
include_lower = input("Include lowercase letters? (y/n): ")
include_digits = input("Include digits? (y/n): ")
include_special = input("Include special characters? (y/n): ")
# defining possible characters
characters = ""
if include_upper.lower() == 'y':
    characters += string.ascii_uppercase
if include_lower.lower() == 'y':
    characters += string.ascii_lowercase
if include_digits.lower() == 'y':
    characters += string.digits
if include_special.lower() == 'y':
    characters += string.punctuation
# making sure user selected something
if characters == "":
    print("You must select at least one character type!")
else:
    # generating random password
    password = ""
    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)