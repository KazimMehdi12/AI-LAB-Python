results = [
    ("AI", 90),
    ("DBS", 78),
    ("OS", 65),
    ("SDA", 55),
    ("DLD", 88),
    ("LA", 45),
    ("DS", 110)
]

grades = {
    "A": 0,
    "B": 0,
    "C": 0,
    "D": 0,
    "F": 0
}

total = 0
count = 0
invalid = 0

print("SUBJECT       MARKS       GRADE")
print("-" * 35)

for subject, marks in results:

    if marks < 0 or marks > 100:
        invalid += 1
        continue

    total += marks
    count += 1

    if marks >= 85:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "F"

    grades[grade] += 1

    print(subject, "          ", marks, "       ", grade)

print("-" * 35)

if count > 0:
    average = total / count
else:
    average = 0

print("Grade Summary:", grades)
print("Invalid Entries:", invalid)
print("Class Average:", round(average, 2))