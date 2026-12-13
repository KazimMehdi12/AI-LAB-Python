from ortools.sat.python import cp_model

def solve_exam_schedule():

    model = cp_model.CpModel()

    subjects = ["Math", "Physics", "AI", "OS", "DB"]

    exam = {}

    for s in subjects:
        exam[s] = model.NewIntVar(1, 6, s)

    model.Add(exam["Math"] != exam["Physics"])
    model.Add(exam["AI"] != exam["OS"])
    model.Add(exam["OS"] != exam["DB"])

    model.Add(exam["Math"] < exam["DB"])

    model.Add(exam["AI"] + 2 <= exam["OS"])

    for day in range(3):

        day_exams = []

        for s in subjects:
            day_exams.append(
                model.NewBoolVar(f"{s}_day_{day}")
            )

            model.Add(
                exam[s] >= 2 * day + 1
            ).OnlyEnforceIf(day_exams[-1])

            model.Add(
                exam[s] <= 2 * day + 2
            ).OnlyEnforceIf(day_exams[-1])

            model.Add(
                exam[s] < 2 * day + 1
            ).OnlyEnforceIf(day_exams[-1].Not())

            model.Add(
                exam[s] > 2 * day + 2
            ).OnlyEnforceIf(day_exams[-1].Not())

        model.Add(sum(day_exams) <= 2)

    for slot in range(1, 7):

        slot_exams = []

        for s in subjects:
            b = model.NewBoolVar(f"{s}_slot_{slot}")

            model.Add(exam[s] == slot).OnlyEnforceIf(b)
            model.Add(exam[s] != slot).OnlyEnforceIf(b.Not())

            slot_exams.append(b)

        model.Add(sum(slot_exams) <= 2)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):

        for s in subjects:
            slot = solver.Value(exam[s])
            day = (slot - 1) // 2 + 1

            print(
                s,
                "Time Slot:", slot,
                "Day:", day
            )

    else:
        print("No solution found")


solve_exam_schedule()