graph = {
    'S': {'A': 4, 'B': 2},
    'A': {'S': 4, 'C': 3},
    'B': {'S': 2, 'C': 2},
    'C': {'A': 3, 'B': 2, 'G': 2},
    'G': {'C': 2}
}

heuristic = {
    'S': 8,
    'A': 6,
    'B': 5,
    'C': 3,
    'G': 0
}

def simple_hill_climbing(graph, heuristic, start, goal):

    current = start
    path = [current]
    total_cost = 0

    while current != goal:

        found = False

        for neighbor, cost in graph[current].items():

            if heuristic[neighbor] < heuristic[current]:

                print("Current Location:", neighbor)
                print("Heuristic:", heuristic[neighbor])

                total_cost += cost
                current = neighbor
                path.append(current)

                found = True
                break

        if not found:
            print("No better neighbor found")
            break

    print("\nSelected Route:", " -> ".join(path))
    print("Heuristic Values:", [heuristic[n] for n in path])
    print("Total Travel Cost:", total_cost)


simple_hill_climbing(graph, heuristic, 'S', 'G')


#Final Route: S -> A -> C -> G
#Total Travel Cost: 9