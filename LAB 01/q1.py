name = input("Enter student name: ")
age = int(input("Enter age: "))
cgpa = float(input("Enter CGPA: "))
courses = input("Enter courses: ").split()

profile = {
    "name": name,
    "age": age,
    "cgpa": cgpa,
    "courses": courses
}

print("\n" + "-" * 40)
print("         STUDENT PROFILE")
print("-" * 40)

for key, value in profile.items():
    print(key, ":", value)

initials = profile["name"][0]

print("Initials:", initials)

print("-" * 40)

print("\nDATA TYPES")

for key, value in profile.items():
    print(key, ":", type(value))

print("-" * 40)