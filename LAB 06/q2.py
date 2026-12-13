graph = {
    'S': {'A': 3, 'B': 2},
    'A': {'S': 3, 'D': 4},
    'B': {'S': 2, 'C': 2},
    'C': {'B': 2, 'D': 2, 'G': 5},
    'D': {'A': 4, 'C': 2, 'G': 3},
    'G': {'C': 5, 'D': 3}
}

heuristic = {
    'S': 7,
    'A': 6,
    'B': 5,
    'C': 3,
    'D': 2,
    'G': 0
}

def beam_search(graph, heuristic, start, goal, beam_width):

    beam = [(start, [start], 0)]
    level = 0

    while beam:

        print("\nLevel", level)
        print("Retained Beam:", [node for node, path, cost in beam])

        for node, path, cost in beam:
            if node == goal:
                print("\nFinal Path:", " -> ".join(path))
                print("Total Path Cost:", cost)
                return

        candidates = []

        for node, path, cost in beam:
            for neighbor, edge_cost in graph[node].items():

                if neighbor not in path:
                    new_path = path + [neighbor]
                    new_cost = cost + edge_cost

                    candidates.append(
                        (heuristic[neighbor], neighbor,
                         new_path, new_cost)
                    )

        candidates.sort(key=lambda x: x[0])

        beam = [
            (node, path, cost)
            for h, node, path, cost in candidates[:beam_width]
        ]

        level += 1

    print("No path found")


beam_search(graph, heuristic, 'S', 'G', 2)