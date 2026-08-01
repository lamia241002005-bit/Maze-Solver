import heapq

from utils import manhattan_distance


def astar(maze):
    """A* Search. Combines the distance already travelled (g) with the
    estimated distance remaining (h) to guarantee the shortest path while
    usually exploring far fewer cells than BFS."""

    start = maze.start
    goal = maze.goal

    counter = 0
    g_score = {start: 0}
    heap = [(manhattan_distance(start, goal), counter, start)]

    visited_order = []
    closed = set()
    parent = {}

    while heap:

        _, _, current = heapq.heappop(heap)

        if current in closed:
            continue

        closed.add(current)
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in maze.get_neighbors(current[0], current[1]):

            tentative_g = g_score[current] + 1

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                parent[neighbor] = current
                counter += 1
                f_score = tentative_g + manhattan_distance(neighbor, goal)
                heapq.heappush(heap, (f_score, counter, neighbor))

    path = []

    if goal in closed:

        node = goal

        while node != start:
            path.append(node)
            node = parent[node]

        path.append(start)
        path.reverse()

    return path, visited_order
