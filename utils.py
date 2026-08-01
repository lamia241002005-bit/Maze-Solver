# ---------------- UTILITY FUNCTIONS ----------------

def manhattan_distance(a, b):
    """Heuristic distance used by Greedy and A* search."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def format_time(seconds):
    """Format a duration in seconds as milliseconds, e.g. '12.34 ms'."""
    return f"{seconds * 1000:.2f} ms"
