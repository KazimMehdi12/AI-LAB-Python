graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "H"],
    "D": ["I"],
    "E": ["G"],
    "F": ["G"],
    "H": [],
    "I": [],
    "G": []
}

from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "H"],
    "D": ["I"],
    "E": ["G"],
    "F": ["G"],
    "H": [],
    "I": [],
    "G": []
}

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    explored = []

    while queue:
        node, path = queue.popleft()
        explored.append(node)

        if node == goal:
            print("UAV Mission: Waste Transportation")
            print("Start Location:", start)
            print("Destination:", goal)
            print("Selected Search Algorithm: BFS")
            print("Nodes Explored:", explored)
            print("UAV Route:", " -> ".join(path))
            print("Route Length:", len(path) - 1, "edges")
            print("Number of Locations:", len(path))
            print("Total Nodes Explored:", len(explored))
            return

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

bfs(graph, "A", "G")




"""

BFS is appropriate because it explores the flight network level by level and finds the shortest route in terms of the number of connections.
The UAV reaches the Recycling Station through:
A → B → E → G
There is also another route:
A → C → F → G
Both routes have 3 edges. BFS selects the first route according to the graph's adjacency order.

"""

"""
DFS (Depth-First Search):
- Explores one branch deeply before backtracking.
- May find a longer route before finding a shorter one.
- Does not guarantee the shortest route.
Therefore, BFS is more suitable for this UAV application.
"""