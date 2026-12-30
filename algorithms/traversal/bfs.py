
from collections import deque


def bfs(graph, start):
    if start not in graph.adjacency_list:
        return []

    visited = set()
    queue = deque([start])
    traversal_order = []

    visited.add(start)

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order
