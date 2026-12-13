import heapq

graph = {
    'S': [('B', 2), ('C', 4)],
    'B': [('G', 2)],
    'C': [('D', 1)],
    'D': [('G', 1)],
    'G': []
}

heuristic = {
    'S': 3,
    'B': 2,
    'C': 1,
    'D': 1,
    'G': 0
}

def greedy_best_first_search(graph, heuristic, start, goal):

    pq = []
    heapq.heappush(pq, (heuristic[start], start, [start]))

    visited = set()
    order = []

    while pq:
        h, node, path = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        if node == goal:
            print("Start Location:", start)
            print("Destination:", goal)
            print("Algorithm: Greedy Best-First Search")
            print("Nodes Explored:", order)
            print("Final Route:", " -> ".join(path))
            print("Route Length:", len(path) - 1, "edges")
            return

        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                heapq.heappush(
                    pq,
                    (heuristic[neighbor], neighbor, path + [neighbor])
                )

greedy_best_first_search(graph, heuristic, 'S', 'G')