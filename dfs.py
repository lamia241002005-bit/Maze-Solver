def dfs(maze):
    """Depth-First Search. Finds *a* path, not necessarily the shortest one."""

    start = maze.start
    goal = maze.goal

    stack = [start]
    visited = {start}
    visited_order = []
    parent = {}

    while stack:

        current = stack.pop()
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in maze.get_neighbors(current[0], current[1]):

            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    path = []

    if goal in visited:

        node = goal

        while node != start:
            path.append(node)
            node = parent[node]

        path.append(start)
        path.reverse()

    return path, visited_order
