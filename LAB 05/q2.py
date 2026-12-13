graph = {
    'S': [('A', 2), ('B', 4), ('C', 3)],
    'A': [('D', 6)],
    'B': [('E', 2)],
    'C': [('E', 2)],
    'D': [('G', 0)],
    'E': [('F', 1)],
    'F': [('G', 0)],
    'G': []
}

import heapq

def best_first_search(graph, start, goal):

    pq = []
    counter = 0

    heapq.heappush(pq, (0, counter, start, [start]))

    visited = set()
    order = []

    while pq:
        value, _, node, path = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        if node == goal:
            print("Start Location:", start)
            print("Destination:", goal)
            print("Algorithm: Best-First Search")
            print("Nodes Visited:", order)
            print("UAV Route:", " -> ".join(path))
            print("Number of Locations:", len(path))
            print("Total Nodes Explored:", len(order))
            return

        for neighbor, evaluation in graph[node]:
            if neighbor not in visited:
                counter += 1
                heapq.heappush(
                    pq,
                    (evaluation, counter, neighbor, path + [neighbor])
                )

best_first_search(graph, 'S', 'G')

