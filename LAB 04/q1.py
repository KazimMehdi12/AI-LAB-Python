graph = {
    "Control Room": ["Storage A", "Storage B"],
    "Storage A": ["Lab 1", "Lab 2"],
    "Storage B": ["Server Room"],
    "Lab 1": ["Debris 1"],
    "Lab 2": ["Debris 2"],
    "Debris 1": ["Maintenance Corridor"],
    "Debris 2": ["Maintenance Corridor"],
    "Server Room": ["Charging Bay"],
    "Charging Bay": ["Maintenance Corridor"],
    "Maintenance Corridor": ["Survivor Room"],
    "Survivor Room": []
}

from collections import deque

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()
    order = []

    while queue:
        node, path = queue.popleft()

        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        if node == goal:
            print("Expansion Order:", order)
            print("Path:", " -> ".join(path))
            return

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))


bfs(graph, "Control Room", "Survivor Room")


#task 01 (b)
def dfs_recursive(graph, node, goal, visited, path, order):
    visited.add(node)
    order.append(node)
    path.append(node)

    if node == goal:
        print("Expansion Order:", order)
        print("Path:", " -> ".join(path))
        return True

    for neighbor in graph[node]:
        if neighbor not in visited:
            if dfs_recursive(graph, neighbor, goal, visited, path, order):
                return True

    path.pop()
    return False


dfs_recursive(
    graph,
    "Control Room",
    "Survivor Room",
    set(),
    [],
    []
)


#task 01 (c)
def dfs_iterative(graph, start, goal):
    stack = [(start, [start])]
    visited = set()
    order = []

    while stack:
        node, path = stack.pop()

        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        if node == goal:
            print("Expansion Order:", order)
            print("Path:", " -> ".join(path))
            return

        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))


dfs_iterative(graph, "Control Room", "Survivor Room")