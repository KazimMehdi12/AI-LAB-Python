# Original tuple
student = ('Nadeem', 28, 3.75)

# Correction 1: Tuples are immutable, so their values cannot be changed.
# Create a new tuple instead of modifying the original tuple.
student = (student[0], 24, student[2])

print("Student Record:", student)


# Correction 2: Function body must be indented.
def show(name, age):
    print('Name:', name)
    print('Age:', age)


# Correction 3: Arguments were passed in the wrong order.
show(student[0], student[1])


# Correction 4: input() returns a string, so convert it to int.
age_entered = int(input('Enter age: '))

# Correction 5: Indent the if body and compare integer values.
if age_entered > 18:
    print('Adult')
else:
    print('Minor')


marks = [90, 85, 78]

# Correction 6: total was not defined. Calculate it using sum manually.
total = 0

for mark in marks:
    total += mark

print('Average:', total / len(marks))