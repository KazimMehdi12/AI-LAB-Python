graph = {
    "Central Command": [
        ("Shelter A", 4),
        ("Shelter B", 2)
    ],
    "Shelter A": [
        ("Street 1", 5),
        ("Street 2", 3)
    ],
    "Shelter B": [
        ("Street 2", 2)
    ],
    "Street 1": [
        ("Hospital Zone", 7)
    ],
    "Street 2": [
        ("Hospital Zone", 4),
        ("Street 3", 6)
    ],
    "Street 3": [
        ("Hospital Zone", 2)
    ],
    "Hospital Zone": []
}


#Task 02 (a)
import heapq

def ucs(graph, start, goal):
    pq = []
    counter = 0

    heapq.heappush(pq, (0, counter, start))

    costs = {start: 0}
    parent = {start: None}
    visited = set()
    order = []

    while pq:
        cost, _, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        if node == goal:
            path = []
            current = goal

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            print("Expansion Order:", order)
            print("Path:", " -> ".join(path))
            print("Total Cost:", cost, "minutes")
            return

        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost

            if neighbor not in costs or new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parent[neighbor] = node

                counter += 1
                heapq.heappush(
                    pq, (new_cost, counter, neighbor)
                )


ucs(graph, "Central Command", "Hospital Zone")

"""
# task 02 (b)
Expansion Order:
Central Command
Shelter B
Shelter A
Street 2
Hospital Zone

Path:
Central Command -> Shelter B -> Street 2 -> Hospital Zone

Total Cost: 8 minutes
"""

