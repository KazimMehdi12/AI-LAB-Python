import heapq

graph = {
    'S': [('A', 3), ('B', 2), ('C', 4)],
    'A': [('D', 4)],
    'B': [('E', 3)],
    'C': [('E', 2), ('F', 5)],
    'D': [('G', 5)],
    'E': [('F', 2)],
    'F': [('G', 3)],
    'G': []
}

heuristic = {
    'S': 10,
    'A': 9,
    'B': 8,
    'C': 7,
    'D': 5,
    'E': 5,
    'F': 3,
    'G': 0
}

def astar(graph, heuristic, start, goal):

    pq = []
    heapq.heappush(pq, (heuristic[start], 0, start))

    g_cost = {start: 0}
    parent = {start: None}
    visited = set()
    explored = []

    while pq:

        f, g, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        explored.append(node)

        print(node, "g =", g, "h =", heuristic[node], "f =", f)

        if node == goal:

            path = []
            current = goal

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            print("\nNodes Explored:", explored)
            print("Final UAV Route:", " -> ".join(path))
            print("Total Route Cost:", g)
            return

        for neighbor, cost in graph[node]:

            new_g = g + cost

            if neighbor not in g_cost or new_g < g_cost[neighbor]:

                g_cost[neighbor] = new_g
                parent[neighbor] = node

                new_f = new_g + heuristic[neighbor]

                heapq.heappush(
                    pq, (new_f, new_g, neighbor)
                )


astar(graph, heuristic, 'S', 'G')

# Total route cost: 10