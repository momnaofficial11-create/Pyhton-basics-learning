# ==========================================================
# University of Engineering and Technology, Lahore
# Department of Computer Engineering
# Course: Fundamentals of Programming & Data Science
# Lab Assignment: Week 1
# Student Name: Momna
# Date: 5 October 2025
# ==========================================================

# ---------- Program 2 ----------
# Calculate Aggregate from ECAT, Inter, Matric Marks

print("Program 2: Aggregate Calculator")

ecat = float(input("Enter ECAT marks (out of 400): "))
inter = float(input("Enter Inter marks (out of 1100): "))
matric = float(input("Enter Matric marks (out of 1100): "))

ecat_per = (ecat / 400) * 100
inter_per = (inter / 1100) * 100
matric_per = (matric / 1100) * 100

agg = (ecat_per * 0.33) + (inter_per * 0.50) + (matric_per * 0.17)

print("Your aggregate is:", round(agg, 2), "%")