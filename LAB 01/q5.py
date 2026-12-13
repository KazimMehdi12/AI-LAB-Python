def match_rule(question, knowledge_base):

    for keyword in knowledge_base:
        if keyword in question.lower():
            return knowledge_base[keyword]

    return None


def session_report(*questions, **stats):

    print("\n" + "=" * 40)
    print("         SESSION REPORT")
    print("=" * 40)

    print("Questions Asked:")

    for q in questions:
        print("-", q)

    print("Matched Rules:", stats["matched"])
    print("Unmatched Rules:", stats["unmatched"])

    return None


knowledge_base = {
    "python": "Python is the main programming language used in AI Lab.",
    "grading": "Lab grading is based on assignments, quizzes and projects.",
    "project": "Students must complete an AI-based semester project.",
    "attendance": "Students should maintain regular lab attendance.",
    "assignment": "Assignments must be submitted before the deadline."
}

name = input("Enter your name: ")

print("\nHello", name, "! Welcome to AI Lab Advisor.")
print("Ask questions about AI Lab.")
print("Type 'exit' to finish.")

questions = []

matched = 0
unmatched = 0

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    questions.append(question)

    answer = match_rule(question, knowledge_base)

    if answer is not None:
        print("Advisor:", answer)
        matched += 1

    else:
        print("Advisor: Sorry, I don't have information about that.")
        unmatched += 1

session_report(*questions, matched=matched, unmatched=unmatched)