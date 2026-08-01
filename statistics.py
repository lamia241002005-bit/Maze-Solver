import csv
from datetime import datetime


class StatisticsTracker:
    """Keeps a running history of every solve attempt so algorithms can be
    compared against each other (and exported / bragged about later)."""

    def __init__(self):
        self.history = []

    def record(self, algorithm, execution_time, nodes_explored, path_length):

        entry = {
            "algorithm": algorithm,
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "execution_time_ms": round(execution_time * 1000, 3),
            "nodes_explored": nodes_explored,
            "path_length": path_length,
        }

        self.history.append(entry)
        return entry

    def best_algorithm(self, entries=None):
        """Best = solved successfully, fewest nodes explored, then fastest."""

        pool = entries if entries is not None else self.history
        successful = [e for e in pool if e["path_length"] > 0]

        if not successful:
            return None

        return min(
            successful,
            key=lambda e: (e["nodes_explored"], e["execution_time_ms"])
        )

    def save_to_csv(self, filepath="maze_results.csv"):

        if not self.history:
            return None

        fieldnames = [
            "algorithm", "timestamp", "execution_time_ms",
            "nodes_explored", "path_length"
        ]

        with open(filepath, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for row in self.history:
                writer.writerow(row)

        return filepath

    def clear(self):
        self.history = []
