graph = {
    "Entrance": [("Room A", 2), ("Room B", 3)],
    "Room A": [("Room C", 2), ("Room D", 5)],
    "Room B": [("Room D", 2)],
    "Room C": [("Treasure Room 1", 4)],
    "Room D": [("Treasure Room 2", 3), ("Trap Room", 1)],
    "Trap Room": [("Treasure Room 3", 2)],
    "Treasure Room 1": [],
    "Treasure Room 2": [],
    "Treasure Room 3": []
}

treasure_values = {
    "Treasure Room 1": 10,
    "Treasure Room 2": 8,
    "Treasure Room 3": 15
}

# Utility = Treasure Value - Path Cost

import heapq

def utility_agent(graph, start, treasure_values):
    pq = [(0, start)]
    costs = {start: 0}
    parent = {start: None}
    visited = set()
    expansion_order = []

    while pq:
        cost, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        expansion_order.append(node)

        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost

            if neighbor not in costs or new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parent[neighbor] = node
                heapq.heappush(pq, (new_cost, neighbor))

    best_treasure = None
    max_utility = float('-inf')

    for treasure, value in treasure_values.items():
        if treasure in costs:
            utility = value - costs[treasure]

            if utility > max_utility:
                max_utility = utility
                best_treasure = treasure

    path = []
    current = best_treasure

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    print("Node Expansion Order:", expansion_order)
    print("Path to Goal:", " -> ".join(path))
    print("Treasure Value:", treasure_values[best_treasure])
    print("Path Cost:", costs[best_treasure])
    print("Total Utility:", max_utility)


utility_agent(graph, "Entrance", treasure_values)

"""
Node Expansion Order:
Entrance
Room A
Room B
Room C
Room D
Trap Room
Treasure Room 1
Treasure Room 2
Treasure Room 3

Path to Goal:
Entrance -> Room B -> Room D -> Trap Room
-> Treasure Room 3

Treasure Value: 15
Path Cost: 8
Total Utility: 7

"""