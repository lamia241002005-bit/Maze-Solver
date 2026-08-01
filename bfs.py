from collections import deque


def bfs(maze):
    """Breadth-First Search. Guarantees the shortest path in an unweighted maze."""

    start = maze.start
    goal = maze.goal

    queue = deque([start])
    visited = {start}
    visited_order = []
    parent = {}

    while queue:

        current = queue.popleft()
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in maze.get_neighbors(current[0], current[1]):

            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    path = []

    if goal in visited:

        node = goal

        while node != start:
            path.append(node)
            node = parent[node]

        path.append(start)
        path.reverse()

    return path, visited_order
