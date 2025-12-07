# ==========================================================
# University of Engineering and Technology, Lahore
# Department of Computer Engineering
# Course: Fundamentals of Programming & Data Science
# Lab Assignment: Week 1
# Student Name: Momna
# Date: 5 October 2025
# ==========================================================

# ---------- Program 4 ----------
# Distance and Quadrant of Points

import math

print("Program 4: Distance and Quadrant")

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

dist = math.sqrt((x2 - x1)*2 + (y2 - y1)*2)
print("Distance =", round(dist, 2))

if x1 > 0 and y1 > 0:
    print("Point 1 in 1st Quadrant")
elif x1 < 0 and y1 > 0:
    print("Point 1 in 2nd Quadrant")
elif x1 < 0 and y1 < 0:
    print("Point 1 in 3rd Quadrant")
elif x1 > 0 and y1 < 0:
    print("Point 1 in 4th Quadrant")
else:
    print("Point 1 on Axis")

if x2 > 0 and y2 > 0:
    print("Point 2 in 1st Quadrant")
elif x2 < 0 and y2 > 0:
    print("Point 2 in 2nd Quadrant")
elif x2 < 0 and y2 < 0:
    print("Point 2 in 3rd Quadrant")
elif x2 > 0 and y2 < 0:
    print("Point 2 in 4th Quadrant")
else:
    print("Point 2 on Axis")