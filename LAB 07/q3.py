from ortools.sat.python import cp_model

def solve_course_timetabling():

    model = cp_model.CpModel()

    courses = {
        "CS101": 35,
        "CS102": 50,
        "AI201": 45,
        "DS202": 60,
        "SE301": 30,
        "ML401": 80
    }

    timeslot = {}
    room = {}

    rooms = {
        "R1": 40,
        "R2": 60,
        "R3": 100
    }

    for c in courses:
        timeslot[c] = model.NewIntVar(1, 4, f"timeslot_{c}")
        room[c] = model.NewIntVar(0, 2, f"room_{c}")

        valid_rooms = [
            i for i, r in enumerate(rooms)
            if rooms[r] >= courses[c]
        ]

        model.AddAllowedAssignments(
            [room[c]], [[i] for i in valid_rooms]
        )

    conflicts = [
        ("CS101", "CS102"),
        ("CS102", "AI201"),
        ("AI201", "ML401"),
        ("DS202", "SE301")
    ]

    for a, b in conflicts:
        model.Add(timeslot[a] != timeslot[b])

    for i, a in enumerate(courses):
        for b in list(courses)[i + 1:]:
            model.Add(
                (timeslot[a] != timeslot[b]) |
                (room[a] != room[b])
            )

    model.Add(timeslot["ML401"] >= 3)
    model.Add(timeslot["DS202"] <= 2)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):

        room_names = list(rooms.keys())

        for c in courses:
            print(
                c,
                "Time Slot:", solver.Value(timeslot[c]),
                "Room:", room_names[solver.Value(room[c])]
            )

    else:
        print("No solution found")


solve_course_timetabling()