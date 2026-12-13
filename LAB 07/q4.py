from ortools.sat.python import cp_model

def solve_vehicle_assignment():

    model = cp_model.CpModel()

    locations = ["L1", "L2", "L3", "L4", "L5"]
    vehicles = ["V1", "V2", "V3"]

    assignment = {}

    for l in locations:
        assignment[l] = model.NewIntVar(0, 2, l)

    model.Add(assignment["L3"] == 2)

    model.Add(assignment["L1"] != assignment["L2"])

    model.Add(
        sum(assignment[l] == 0 for l in locations) <= 2
    )

    model.Add(
        sum(assignment[l] == 1 for l in locations) <= 2
    )

    model.Add(
        sum(assignment[l] == 2 for l in locations) <= 3
    )

    count_v1 = sum(assignment[l] == 0 for l in locations)
    count_v2 = sum(assignment[l] == 1 for l in locations)

    model.Add(count_v1 - count_v2 <= 1)
    model.Add(count_v2 - count_v1 <= 1)

    model.Add(
        (assignment["L4"] != 0) |
        (assignment["L5"] == 0)
    )

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):

        for l in locations:
            print(l, ":", vehicles[solver.Value(assignment[l])])

    else:
        print("No solution found")


solve_vehicle_assignment()