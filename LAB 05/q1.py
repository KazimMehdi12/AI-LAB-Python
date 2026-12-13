maze = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["G"],
    "F": ["G"],
    "G": []
}

start = "A"
goals = {"D", "G"}

from collections import deque

def bfs_multiple_goals(maze, start, goals):

    queue = deque([(start, frozenset(), [start])])
    visited = set()
    explored = []

    while queue:
        node, found, path = queue.popleft()

        if node in goals:
            found = found | {node}

        state = (node, found)

        if state in visited:
            continue

        visited.add(state)
        explored.append(node)

        if found == goals:
            print("Nodes Explored:", explored)
            print("Path:", " -> ".join(path))
            print("Goals Visited:", found)
            print("Total Locations:", len(path))
            return

        for neighbor in maze[node]:
            new_path = path + [neighbor]
            queue.append((neighbor, found, new_path))

    print("No path covering all goals found")


bfs_multiple_goals(maze, "A", {"D", "G"})

