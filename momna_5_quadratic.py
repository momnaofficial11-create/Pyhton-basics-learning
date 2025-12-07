# ==========================================================
# University of Engineering and Technology, Lahore
# Department of Computer Engineering
# Course: Fundamentals of Programming & Data Science
# Lab Assignment: Week 1
# Student Name: Momna
# Date: 5 October 2025
# ==========================================================

# ---------- Program 5 ----------
# Quadratic Equation Roots

import math

print("Program 5: Quadratic Equation")

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

d = (b**2) - (4*a*c)
print("Discriminant =", d)

if d > 0:
    print("Roots are real and distinct")
elif d == 0:
    print("Roots are real and equal")
else:
    print("Roots are imaginary")

if d >= 0:
    r1 = (-b + math.sqrt(d)) / (2*a)
    r2 = (-b - math.sqrt(d)) / (2*a)
    print("Root1 =", r1)
    print("Root2 =", r2)
else:
    print("No real roots")