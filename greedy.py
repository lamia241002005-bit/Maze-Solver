import heapq

from utils import manhattan_distance


def greedy(maze):
    """Greedy Best-First Search. Always expands the cell that *looks* closest
    to the goal (by Manhattan distance), ignoring how far it has already
    travelled. Fast, but not guaranteed to find the shortest path."""

    start = maze.start
    goal = maze.goal

    counter = 0  # tie-breaker so heapq never compares tuples directly
    heap = [(manhattan_distance(start, goal), counter, start)]

    visited = {start}
    visited_order = []
    parent = {}

    while heap:

        _, _, current = heapq.heappop(heap)
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in maze.get_neighbors(current[0], current[1]):

            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                counter += 1
                heapq.heappush(
                    heap,
                    (manhattan_distance(neighbor, goal), counter, neighbor)
                )

    path = []

    if goal in visited:

        node = goal

        while node != start:
            path.append(node)
            node = parent[node]

        path.append(start)
        path.reverse()

    return path, visited_order
