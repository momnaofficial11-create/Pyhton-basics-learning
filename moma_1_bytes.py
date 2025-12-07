# ==========================================================
# University of Engineering and Technology, Lahore
# Department of Computer Engineering
# Course: Fundamentals of Programming & Data Science
# Lab Assignment: Week 1
# Student Name: Momna
# Date: 5 October 2025
# ==========================================================

# ---------- Program 1 ----------
# Convert Bytes into MB and GB

print("Program 1: Convert Bytes to MB and GB")

bytes_value = int(input("Enter bytes: "))

mb = bytes_value / (1024 * 1024)
gb = bytes_value / (1024 * 1024 * 1024)

print("In MB =", round(mb, 2))
print("In GB =", round(gb, 4))