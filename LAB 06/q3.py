graph = {
    'S': {'A': 4, 'B': 3, 'C': 5},
    'A': {'S': 4, 'D': 4},
    'B': {'S': 3, 'D': 2, 'E': 4},
    'C': {'S': 5, 'E': 2},
    'D': {'A': 4, 'B': 2, 'G': 5},
    'E': {'B': 4, 'C': 2, 'G': 3},
    'G': {'D': 5, 'E': 3}
}

heuristic = {
    'S': 10,
    'A': 7,
    'B': 6,
    'C': 8,
    'D': 4,
    'E': 3,
    'G': 0
}

def steepest_ascent(graph, heuristic, start, goal):

    current = start
    path = [current]
    total_cost = 0

    while current != goal:

        neighbors = graph[current]

        best = min(
            neighbors,
            key=lambda node: heuristic[node]
        )

        if heuristic[best] >= heuristic[current]:
            print("No better neighbor found")
            break

        total_cost += neighbors[best]
        current = best
        path.append(current)

        print("Current Location:", current)
        print("Heuristic:", heuristic[current])

    print("\nFinal Route:", " -> ".join(path))
    print("Total Travel Cost:", total_cost)


steepest_ascent(graph, heuristic, 'S', 'G')