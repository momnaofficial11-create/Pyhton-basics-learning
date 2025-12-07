# Candidates Program Task

eng = {"Ali", "Sara", "Hiba", "Usman", "Zara"}
non_eng = {"Hiba", "Awais", "Usman", "Maryam"}

both = eng.intersection(non_eng)
total = eng.union(non_eng)

print("Candidates in both programs:")
for x in both:
    print(x)

print("Total number of candidates:", len(total))