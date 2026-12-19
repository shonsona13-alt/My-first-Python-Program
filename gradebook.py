# ================================
# STUDENT GRADE BOOK
# ================================

# ---------- PART 1: the dictionary ----------

grades = {
    "John": 85,
    "Sarah": 92,
    "Mike": 78,
    "Emma": 95,
    "David": 88
}

# ---------- PART 2: class average ----------

total = 0

for score in grades.values():
    total += score

average = total / len(grades)

print("Class average:", average)


# ---------- PART 3: highest score ----------

top_name = ""
top_score = 0

for name, score in grades.items():
    if score > top_score:
        top_name = name
        top_score = score

print("Highest scorer:", top_name)
print("Highest score:", top_score)


# ---------- PART 4: look up a student ----------

student = input("Enter a student name: ")

print("Student score:", grades.get(student, "Not found"))