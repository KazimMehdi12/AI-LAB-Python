# Knowledge base: Department and keywords
rules = {
    "IT Support": ["wifi", "laptop", "password"],
    "Accounts": ["fee", "payment", "refund"],
    "Administration": ["id card", "certificate", "documents"],
    "General Office": ["schedule", "information"]
}


# Function to route complaints
def route(complaint, rules, fallback="General Office"):

    complaint = complaint.lower()

    for department, keywords in rules.items():

        for keyword in keywords:

            if keyword in complaint:
                return department

    return fallback


# Function to generate report
def evaluate(*results, **info):

    print("\n===== FINAL REPORT =====")

    print("Analyst:", info["analyst"])

    print("Total Complaints:", len(results))

    print("Results:", results)

    return None


# Sample complaints with correct departments
complaints = [
    ("My wifi is not working", "IT Support"),
    ("I forgot my laptop password", "IT Support"),
    ("I need to pay my semester fee", "Accounts"),
    ("I want a fee refund", "Accounts"),
    ("I lost my id card", "Administration"),
    ("I need my certificate", "Administration"),
    ("I need information about the schedule", "General Office"),
    ("My laptop is not starting", "IT Support")
]


correct = 0
incorrect = 0

department_count = {}

results = []

print("COMPLAINT ROUTING TABLE")
print("-" * 65)

for complaint, true_department in complaints:

    predicted = route(complaint, rules)

    if predicted == true_department:
        status = "Correct"
        correct += 1
    else:
        status = "Incorrect"
        incorrect += 1

    results.append(status)

    if predicted in department_count:
        department_count[predicted] += 1
    else:
        department_count[predicted] = 1

    print("\nComplaint:", complaint)
    print("Predicted:", predicted)
    print("Actual:", true_department)
    print("Status:", status)


# Calculate accuracy
total = len(complaints)
accuracy = (correct / total) * 100

print("\n===== STATISTICS =====")

print("Correct:", correct)
print("Incorrect:", incorrect)
print("Accuracy:", accuracy, "%")

print("Department Counts:", department_count)


# Final report using *args and **kwargs
evaluate(*results, analyst="Khadeejah")