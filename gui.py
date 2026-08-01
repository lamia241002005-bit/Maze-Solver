import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import time

from maze import Maze
from bfs import bfs
from dfs import dfs
from greedy import greedy
from astar import astar
from statistics import StatisticsTracker
from theme import get_theme


ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "Greedy": greedy,
    "A*": astar,
}

SPEEDS = {
    "Fast": (2, 5),
    "Normal": (8, 20),
    "Slow": (25, 50),
}


class MazeSolverGUI:

    def __init__(self):

        self.window = tk.Tk()
        self.window.title("AI Maze Solver Pro")
        self.window.geometry("1300x850")
        self.window.resizable(False, False)

        self.rows = 20
        self.cols = 20

        self.maze = Maze(self.rows, self.cols)
        self.stats_tracker = StatisticsTracker()

        self.theme_name = "dark"
        self.colors = get_theme(self.theme_name)

        self.cells = []
        self.stat_value_labels = {}
        self.best_label = None

        self.window.configure(bg=self.colors["window_bg"])

        self.create_title()
        self.create_controls()

        body = tk.Frame(self.window, bg=self.colors["window_bg"])
        body.pack(pady=5)

        self.grid_frame = tk.Frame(body, bg=self.colors["window_bg"])
        self.grid_frame.grid(row=0, column=0, padx=10)

        self.side_frame = tk.Frame(body, bg=self.colors["window_bg"])
        self.side_frame.grid(row=0, column=1, padx=10, sticky="n")

        self.create_statistics(self.side_frame)
        self.create_history(self.side_frame)
        self.create_grid(self.grid_frame)

        self.set_start_goal()

    # ---------------- TITLE ----------------

    def create_title(self):

        self.title_label = tk.Label(
            self.window,
            text="AI MAZE SOLVER PRO",
            font=("Arial", 24, "bold"),
            bg=self.colors["window_bg"],
            fg=self.colors["text"]
        )
        self.title_label.pack(pady=10)

    # ---------------- CONTROLS ----------------

    def create_controls(self):

        self.controls_frame = tk.Frame(self.window, bg=self.colors["window_bg"])
        self.controls_frame.pack(pady=5)

        # Row 1: dropdowns
        row1 = tk.Frame(self.controls_frame, bg=self.colors["window_bg"])
        row1.pack(pady=3)

        tk.Label(
            row1, text="Algorithm", bg=self.colors["window_bg"],
            fg=self.colors["text"], font=("Arial", 11, "bold")
        ).grid(row=0, column=0, padx=5)

        self.algorithm = ttk.Combobox(
            row1, values=list(ALGORITHMS.keys()), state="readonly", width=12
        )
        self.algorithm.current(0)
        self.algorithm.grid(row=0, column=1, padx=5)

        tk.Label(
            row1, text="Speed", bg=self.colors["window_bg"],
            fg=self.colors["text"], font=("Arial", 11, "bold")
        ).grid(row=0, column=2, padx=(20, 5))

        self.speed = ttk.Combobox(
            row1, values=list(SPEEDS.keys()), state="readonly", width=10
        )
        self.speed.current(1)
        self.speed.grid(row=0, column=3, padx=5)

        # Row 2: action buttons
        row2 = tk.Frame(self.controls_frame, bg=self.colors["window_bg"])
        row2.pack(pady=6)

        buttons = [
            ("Solve", self.solve_maze),
            ("Compare All", self.compare_all_algorithms),
            ("Perfect Maze", self.generate_perfect_maze),
            ("Random Walls", self.random_maze),
            ("Random Start/Goal", self.randomize_start_goal),
            ("Clear", self.clear_maze),
            ("Reset", self.reset_maze),
            ("Save Results", self.save_results),
            ("Toggle Theme", self.toggle_theme),
        ]

        for i, (text, command) in enumerate(buttons):
            tk.Button(
                row2, text=text, width=14, command=command
            ).grid(row=i // 5, column=i % 5, padx=4, pady=4)

    # ---------------- STATISTICS ----------------

    def create_statistics(self, parent):

        self.stats_frame = tk.LabelFrame(
            parent,
            text="Statistics",
            bg=self.colors["panel_bg"],
            fg=self.colors["text"],
            padx=10,
            pady=10,
            font=("Arial", 11, "bold")
        )
        self.stats_frame.pack(pady=5, fill="x")

        labels = [
            "Algorithm",
            "Start Time",
            "End Time",
            "Execution Time",
            "Nodes Explored",
            "Path Length",
        ]

        for i, text in enumerate(labels):

            tk.Label(
                self.stats_frame, text=text + " :", bg=self.colors["panel_bg"],
                fg=self.colors["subtext"], anchor="w", width=15
            ).grid(row=i, column=0, sticky="w")

            value_label = tk.Label(
                self.stats_frame, text="--", bg=self.colors["panel_bg"],
                fg=self.colors["text"], anchor="w", font=("Arial", 10, "bold")
            )
            value_label.grid(row=i, column=1, sticky="w")

            self.stat_value_labels[text] = value_label

        self.best_label = tk.Label(
            self.stats_frame, text="Run 'Compare All' to find the best algorithm",
            bg=self.colors["panel_bg"], fg=self.colors["accent"],
            wraplength=220, justify="left", font=("Arial", 9, "italic")
        )
        self.best_label.grid(row=len(labels), column=0, columnspan=2, pady=(8, 0), sticky="w")

    # ---------------- HISTORY / LEADERBOARD ----------------

    def create_history(self, parent):

        history_frame = tk.LabelFrame(
            parent,
            text="Run History",
            bg=self.colors["panel_bg"],
            fg=self.colors["text"],
            padx=5,
            pady=5,
            font=("Arial", 11, "bold")
        )
        history_frame.pack(pady=5, fill="x")

        columns = ("algo", "time", "nodes", "path")

        self.history_tree = ttk.Treeview(
            history_frame, columns=columns, show="headings", height=10
        )

        self.history_tree.heading("algo", text="Algo")
        self.history_tree.heading("time", text="ms")
        self.history_tree.heading("nodes", text="Nodes")
        self.history_tree.heading("path", text="Path")

        for col, w in zip(columns, (55, 55, 55, 55)):
            self.history_tree.column(col, width=w, anchor="center")

        self.history_tree.pack()

    def refresh_history(self):

        self.history_tree.delete(*self.history_tree.get_children())

        for entry in self.stats_tracker.history[-15:]:
            self.history_tree.insert("", "end", values=(
                entry["algorithm"],
                f"{entry['execution_time_ms']:.1f}",
                entry["nodes_explored"],
                entry["path_length"],
            ))

    # ---------------- GRID ----------------

    def create_grid(self, parent):

        self.cells = []

        for r in range(self.rows):

            row = []

            for c in range(self.cols):

                cell = tk.Label(
                    parent,
                    width=2,
                    height=1,
                    bg=self.colors["empty"],
                    relief="solid",
                    borderwidth=1
                )

                cell.grid(row=r, column=c)

                cell.bind("<Button-1>", self.draw_wall)
                cell.bind("<B1-Motion>", self.drag_wall)

                row.append(cell)

            self.cells.append(row)

    # ---------------- START & GOAL ----------------

    def set_start_goal(self):

        sr, sc = self.maze.start
        gr, gc = self.maze.goal

        self.cells[sr][sc].config(bg=self.colors["start"])
        self.cells[gr][gc].config(bg=self.colors["goal"])

    # ---------------- DRAW WALL ----------------

    def draw_wall(self, event):

        info = event.widget.grid_info()
        row, col = info["row"], info["column"]
        self._toggle_wall_at(row, col)

    def drag_wall(self, event):

        widget = event.widget.winfo_containing(event.x_root, event.y_root)

        if widget is None or not hasattr(widget, "grid_info"):
            return

        info = widget.grid_info()

        if "row" not in info:
            return

        row, col = info["row"], info["column"]

        if (row, col) == self.maze.start or (row, col) == self.maze.goal:
            return

        widget.config(bg=self.colors["wall"])
        self.maze.add_wall(row, col)

    def _toggle_wall_at(self, row, col):

        if (row, col) == self.maze.start or (row, col) == self.maze.goal:
            return

        if self.maze.grid[row][col] == self.maze.WALL:
            self.cells[row][col].config(bg=self.colors["empty"])
            self.maze.remove_wall(row, col)
        else:
            self.cells[row][col].config(bg=self.colors["wall"])
            self.maze.add_wall(row, col)

    # ---------------- CLEAR ----------------

    def clear_maze(self):

        for r in range(self.rows):
            for c in range(self.cols):
                self.cells[r][c].config(bg=self.colors["empty"])

        self.set_start_goal()

    # ---------------- RESET ----------------

    def reset_maze(self):

        self.maze.reset()
        self.clear_maze()
        self._reset_stats_panel()

    # ---------------- RANDOM WALL MAZE ----------------

    def random_maze(self):

        self.maze.generate_random_maze()
        self._redraw_grid_from_maze()
        self._reset_stats_panel()

    # ---------------- PERFECT MAZE ----------------

    def generate_perfect_maze(self):

        self.maze.generate_perfect_maze()
        self._redraw_grid_from_maze()
        self._reset_stats_panel()

    # ---------------- RANDOM START / GOAL ----------------

    def randomize_start_goal(self):

        self.maze.randomize_start_goal()
        self._redraw_grid_from_maze()
        self._reset_stats_panel()

    # ---------------- REDRAW HELPERS ----------------

    def _redraw_grid_from_maze(self):

        for r in range(self.rows):
            for c in range(self.cols):

                if self.maze.grid[r][c] == self.maze.WALL:
                    self.cells[r][c].config(bg=self.colors["wall"])
                else:
                    self.cells[r][c].config(bg=self.colors["empty"])

        self.set_start_goal()

    def _reset_stats_panel(self):

        for label in self.stat_value_labels.values():
            label.config(text="--")

    # ---------------- SOLVE ----------------

    def solve_maze(self):

        algo_name = self.algorithm.get()
        algo_func = ALGORITHMS[algo_name]

        visited_delay, path_delay = SPEEDS[self.speed.get()]

        start_wall_clock = time.strftime("%H:%M:%S")
        start_perf = time.perf_counter()

        path, visited_order = algo_func(self.maze)

        end_perf = time.perf_counter()
        end_wall_clock = time.strftime("%H:%M:%S")

        execution_time = end_perf - start_perf
        nodes_explored = len(visited_order)
        path_length = len(path) if path else 0

        # Redraw base maze (walls only, clears any old path/visited coloring)
        self._redraw_grid_from_maze()

        # Animate explored cells
        for row, col in visited_order:

            if (row, col) in (self.maze.start, self.maze.goal):
                continue

            self.cells[row][col].config(bg=self.colors["visited"])
            self.window.update()
            self.window.after(visited_delay)

        # Animate final path on top
        for row, col in path:

            if (row, col) in (self.maze.start, self.maze.goal):
                continue

            self.cells[row][col].config(bg=self.colors["path"])
            self.window.update()
            self.window.after(path_delay)

        self.set_start_goal()

        if not path:
            messagebox.showinfo("No Path Found", f"{algo_name} could not find a path to the goal.")

        entry = self.stats_tracker.record(
            algo_name, execution_time, nodes_explored, path_length
        )

        self._update_stats_panel(entry, start_wall_clock, end_wall_clock)
        self.refresh_history()

    def _update_stats_panel(self, entry, start_wall_clock, end_wall_clock):

        self.stat_value_labels["Algorithm"].config(text=entry["algorithm"])
        self.stat_value_labels["Start Time"].config(text=start_wall_clock)
        self.stat_value_labels["End Time"].config(text=end_wall_clock)
        self.stat_value_labels["Execution Time"].config(text=f"{entry['execution_time_ms']:.2f} ms")
        self.stat_value_labels["Nodes Explored"].config(text=str(entry["nodes_explored"]))
        self.stat_value_labels["Path Length"].config(
            text=str(entry["path_length"]) if entry["path_length"] else "No path"
        )

    # ---------------- COMPARE ALL ALGORITHMS ----------------

    def compare_all_algorithms(self):

        results = []

        for name, func in ALGORITHMS.items():

            start_perf = time.perf_counter()
            path, visited_order = func(self.maze)
            end_perf = time.perf_counter()

            entry = self.stats_tracker.record(
                name,
                end_perf - start_perf,
                len(visited_order),
                len(path) if path else 0,
            )
            results.append(entry)

        self.refresh_history()

        best = self.stats_tracker.best_algorithm(results)

        if best:
            self.best_label.config(
                text=(
                    f"Best on this maze: {best['algorithm']}  "
                    f"({best['nodes_explored']} nodes, "
                    f"{best['execution_time_ms']:.2f} ms)"
                )
            )
        else:
            self.best_label.config(text="No algorithm found a path on this maze.")

        self._show_comparison_window(results, best)

    def _show_comparison_window(self, results, best):

        win = tk.Toplevel(self.window)
        win.title("Algorithm Comparison")
        win.configure(bg=self.colors["panel_bg"])
        win.geometry("480x260")

        tk.Label(
            win, text="Algorithm Comparison", font=("Arial", 14, "bold"),
            bg=self.colors["panel_bg"], fg=self.colors["text"]
        ).pack(pady=8)

        columns = ("algo", "time", "nodes", "path")
        tree = ttk.Treeview(win, columns=columns, show="headings", height=6)

        tree.heading("algo", text="Algorithm")
        tree.heading("time", text="Time (ms)")
        tree.heading("nodes", text="Nodes Explored")
        tree.heading("path", text="Path Length")

        for col in columns:
            tree.column(col, width=110, anchor="center")

        tree.pack(padx=10, pady=5)

        for entry in results:
            path_display = entry["path_length"] if entry["path_length"] else "No path"
            tag = "best" if best and entry is best else ""
            tree.insert("", "end", values=(
                entry["algorithm"], f"{entry['execution_time_ms']:.2f}",
                entry["nodes_explored"], path_display
            ), tags=(tag,))

        tree.tag_configure("best", background="#F1C40F")

        if best:
            tk.Label(
                win,
                text=f"🏆 Winner: {best['algorithm']} (fewest nodes explored, then fastest)",
                bg=self.colors["panel_bg"], fg=self.colors["accent"],
                font=("Arial", 10, "bold")
            ).pack(pady=8)

    # ---------------- SAVE RESULTS ----------------

    def save_results(self):

        if not self.stats_tracker.history:
            messagebox.showinfo("Nothing to Save", "Solve the maze at least once first.")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="maze_results.csv",
        )

        if not filepath:
            return

        self.stats_tracker.save_to_csv(filepath)
        messagebox.showinfo("Saved", f"Results saved to:\n{filepath}")

    # ---------------- THEME ----------------

    def toggle_theme(self):

        self.theme_name = "light" if self.theme_name == "dark" else "dark"
        self.colors = get_theme(self.theme_name)

        self.window.configure(bg=self.colors["window_bg"])
        self.title_label.config(bg=self.colors["window_bg"], fg=self.colors["text"])
        self.controls_frame.config(bg=self.colors["window_bg"])
        self.grid_frame.config(bg=self.colors["window_bg"])
        self.side_frame.config(bg=self.colors["window_bg"])

        self.stats_frame.config(bg=self.colors["panel_bg"], fg=self.colors["text"])
        for child in self.stats_frame.winfo_children():
            child.config(bg=self.colors["panel_bg"])
        for label in self.stat_value_labels.values():
            label.config(fg=self.colors["text"])
        self.best_label.config(bg=self.colors["panel_bg"], fg=self.colors["accent"])

        self._redraw_grid_from_maze()

    # ---------------- RUN ----------------

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    app = MazeSolverGUI()
    app.run()
