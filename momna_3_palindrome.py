# ==========================================================
# University of Engineering and Technology, Lahore
# Department of Computer Engineering
# Course: Fundamentals of Programming & Data Science
# Lab Assignment: Week 1
# Student Name: Momna
# Date: 5 October 2025
# ==========================================================

# ---------- Program 3 ----------
# Check Palindrome Number

print("Program 3: Palindrome Number")

num = input("Enter number: ")

if num == num[::-1]:
    print("It is palindrome")
else:
    print("Not palindrome")