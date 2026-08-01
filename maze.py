import random


class Maze:

    EMPTY = 0
    WALL = 1
    START = 2
    GOAL = 3
    PATH = 4
    VISITED = 5

    def __init__(self, rows=20, cols=20):

        self.rows = rows
        self.cols = cols

        self.start = (0, 0)
        self.goal = (rows - 1, cols - 1)

        self.create_empty_maze()

    # Create Empty Maze
    def create_empty_maze(self):

        self.grid = [
            [self.EMPTY for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

        self.grid[self.start[0]][self.start[1]] = self.START
        self.grid[self.goal[0]][self.goal[1]] = self.GOAL

    # Random Maze Generator
    def generate_random_maze(self, wall_probability=0.30):

        # Empty Maze
        self.grid = [
            [self.EMPTY for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

        # Random Start
        self.start = (
            random.randint(0, self.rows - 1),
            random.randint(0, self.cols - 1)
        )

        # Random Goal
        while True:

            self.goal = (
                random.randint(0, self.rows - 1),
                random.randint(0, self.cols - 1)
            )

            if self.goal != self.start:
                break

        # Random Walls
        for r in range(self.rows):
            for c in range(self.cols):

                if (r, c) == self.start:
                    continue

                if (r, c) == self.goal:
                    continue

                if random.random() < wall_probability:
                    self.grid[r][c] = self.WALL

        # Place Start & Goal
        self.grid[self.start[0]][self.start[1]] = self.START
        self.grid[self.goal[0]][self.goal[1]] = self.GOAL

    # Perfect Maze Generator (Recursive Backtracking)
    def generate_perfect_maze(self):
        """Carves a 'perfect' maze (exactly one path between any two cells)
        using randomized recursive backtracking. Produces much more
        interesting, corridor-like mazes than random wall scattering."""

        import sys

        # Start fully walled in
        self.grid = [
            [self.WALL for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

        old_limit = sys.getrecursionlimit()
        sys.setrecursionlimit(max(old_limit, self.rows * self.cols + 100))

        def carve(r, c):

            self.grid[r][c] = self.EMPTY

            directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]
            random.shuffle(directions)

            for dr, dc in directions:

                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < self.rows
                    and 0 <= nc < self.cols
                    and self.grid[nr][nc] == self.WALL
                ):
                    # Knock down the wall between the two cells
                    self.grid[r + dr // 2][c + dc // 2] = self.EMPTY
                    carve(nr, nc)

        carve(0, 0)
        sys.setrecursionlimit(old_limit)

        # Anchor start/goal to carved (even-indexed) cells
        self.start = (0, 0)

        gr = self.rows - 1 if (self.rows - 1) % 2 == 0 else self.rows - 2
        gc = self.cols - 1 if (self.cols - 1) % 2 == 0 else self.cols - 2
        self.goal = (gr, gc)

        self.grid[self.start[0]][self.start[1]] = self.START
        self.grid[self.goal[0]][self.goal[1]] = self.GOAL

    # Randomize Start & Goal (keeps existing walls, guarantees solvable)
    def randomize_start_goal(self, max_attempts=300):

        # Clear old markers back to empty floor
        if self.grid[self.start[0]][self.start[1]] == self.START:
            self.grid[self.start[0]][self.start[1]] = self.EMPTY
        if self.grid[self.goal[0]][self.goal[1]] == self.GOAL:
            self.grid[self.goal[0]][self.goal[1]] = self.EMPTY

        open_cells = [
            (r, c)
            for r in range(self.rows)
            for c in range(self.cols)
            if self.grid[r][c] != self.WALL
        ]

        if len(open_cells) < 2:
            # No room to move, fall back to opposite corners
            self.start = (0, 0)
            self.goal = (self.rows - 1, self.cols - 1)
        else:
            for _ in range(max_attempts):

                new_start, new_goal = random.sample(open_cells, 2)
                self.start, self.goal = new_start, new_goal

                if self.is_reachable():
                    break

        self.grid[self.start[0]][self.start[1]] = self.START
        self.grid[self.goal[0]][self.goal[1]] = self.GOAL

    # Check whether goal can currently be reached from start
    def is_reachable(self):

        from collections import deque

        visited = {self.start}
        queue = deque([self.start])

        while queue:

            current = queue.popleft()

            if current == self.goal:
                return True

            for neighbor in self.get_neighbors(current[0], current[1]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return False

    # Reset Maze
    def reset(self):
        self.create_empty_maze()

    # Check Valid Cell
    def is_valid(self, row, col):

        return (
            0 <= row < self.rows
            and
            0 <= col < self.cols
        )

    # Check Wall
    def is_wall(self, row, col):

        return self.grid[row][col] == self.WALL

    # Add Wall
    def add_wall(self, row, col):

        if (row, col) != self.start and (row, col) != self.goal:
            self.grid[row][col] = self.WALL

    # Remove Wall
    def remove_wall(self, row, col):

        if self.grid[row][col] == self.WALL:
            self.grid[row][col] = self.EMPTY

    # Get Neighbors
    def get_neighbors(self, row, col):

        neighbors = []

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            nr = row + dr
            nc = col + dc

            if self.is_valid(nr, nc):

                if not self.is_wall(nr, nc):
                    neighbors.append((nr, nc))

        return neighbors

    # Print Maze
    def display(self):

        for row in self.grid:
            print(row)