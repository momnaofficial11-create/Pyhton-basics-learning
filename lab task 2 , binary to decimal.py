# Program: Convert Binary to Decimal

# taking binary number as input from user
binary = input("Enter a binary number: ")
# initializing variables
decimal = 0
power = 0
# converting string to integer for processing
num = int(binary)
# using while loop to convert binary to decimal
while num > 0:
    digit = num % 10
    decimal = decimal + digit * (2 ** power)
    num = num // 10
    power = power + 1
# displaying the result
print("Decimal equivalent is:", decimal)