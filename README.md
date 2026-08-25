#  AI Maze Solver Pro

A Python-based **AI Maze Solver** with an interactive Tkinter GUI.
This project demonstrates and compares different **Artificial Intelligence search algorithms** for finding paths through a maze.

##  Project Overview

**AI Maze Solver Pro** is an interactive maze-solving application developed using **Python and Tkinter**.

The application allows users to:

* Create and edit maze walls manually
* Generate random mazes
* Generate perfect mazes
* Randomize Start and Goal positions
* Select different search algorithms
* Visualize explored nodes and final paths
* Compare algorithms based on performance
* View execution statistics
* Save results as a CSV file
* Switch between Dark and Light themes

---

##  Algorithms Used

This project implements four popular search algorithms:

### 1. Breadth-First Search (BFS)

BFS explores the maze level by level.

**Advantages:**

* Guarantees the shortest path in an unweighted maze
* Simple and reliable

**File:** `bfs.py`

---

### 2. Depth-First Search (DFS)

DFS explores one path as deeply as possible before backtracking.

**Advantages:**

* Simple implementation
* Can find a path quickly

**Limitation:**

* Does not guarantee the shortest path

**File:** `dfs.py`

---

### 3. Greedy Best-First Search

Greedy Search chooses the cell that appears closest to the goal using **Manhattan Distance**.

**Advantages:**

* Usually explores fewer cells
* Can be fast

**Limitation:**

* Does not guarantee the shortest path

**File:** `greedy.py`

---

### 4. A* Search

A* combines the cost already travelled with an estimated distance to the goal.

Formula:

```text
f(n) = g(n) + h(n)
```

Where:

* `g(n)` = cost from Start to current cell
* `h(n)` = estimated cost from current cell to Goal
* `f(n)` = total estimated cost

A* uses **Manhattan Distance** as its heuristic.

**File:** `astar.py`

---

##  Main Features

###  Interactive Maze Grid

The user can create walls directly on the maze grid by clicking or dragging the mouse.

###  Random Walls

Automatically generates a maze containing random walls.

###  Perfect Maze

Generates a corridor-based maze using **Recursive Backtracking**.

###  Random Start & Goal

Automatically selects new Start and Goal positions while keeping the maze solvable.

### Maze Visualization

The application visually displays:

* 🟢 Start
* 🔴 Goal
* 🔵 Visited Cells
* 🟡 Final Path
* ⬛ Walls

###  Statistics

After solving a maze, the application shows:

* Algorithm
* Start Time
* End Time
* Execution Time
* Nodes Explored
* Path Length

###  Algorithm Comparison

The **Compare All** option runs:

```text
BFS
DFS
Greedy
A*
```

and compares their:

* Execution time
* Nodes explored
* Path length

The application also identifies the best-performing algorithm for the current maze.

###  Save Results

Performance results can be exported as a CSV file.

Example:

```text
algorithm,timestamp,execution_time_ms,nodes_explored,path_length
BFS,18:30:15,0.245,120,35
DFS,18:30:16,0.190,145,47
Greedy,18:30:16,0.160,80,35
A*,18:30:17,0.210,72,35
```

### 🌗 Theme Support

The GUI supports:

* Dark Theme
* Light Theme

---

##  Project Structure

```text
Maze-Solver/
│
├── main.py
├── gui.py
├── maze.py
├── bfs.py
├── dfs.py
├── greedy.py
├── astar.py
├── statistics.py
├── theme.py
├── utils.py
└── README.md
```

### File Description

| File            | Description                                          |
| --------------- | ---------------------------------------------------- |
| `main.py`       | Starts the application                               |
| `gui.py`        | Main Tkinter GUI and application controls            |
| `maze.py`       | Maze creation, walls, Start/Goal and maze generation |
| `bfs.py`        | Breadth-First Search                                 |
| `dfs.py`        | Depth-First Search                                   |
| `greedy.py`     | Greedy Best-First Search                             |
| `astar.py`      | A* Search                                            |
| `statistics.py` | Performance tracking and CSV export                  |
| `theme.py`      | Dark and Light theme settings                        |
| `utils.py`      | Utility functions such as Manhattan Distance         |

---

## 🛠️ Technologies Used

* **Python 3**
* **Tkinter**
* **Heap Queue (`heapq`)**
* **Deque (`collections.deque`)**
* **CSV**
* **Random**
* **DateTime**
* **Artificial Intelligence Search Algorithms**

---

##  Requirements

Python 3.x is required.

Most required modules are included in Python's standard library, so no external package installation is necessary.

---

## How to Run

### Step 1: Download or Clone the Project

```bash
git clone <your-github-repository-url>
```

### Step 2: Open the Project Folder

```bash
cd Maze-Solver
```

### Step 3: Run the Application

```bash
python main.py
```

The **AI Maze Solver Pro** window will open.

---

##  How to Use

### Step 1 — Select Algorithm

Choose one:

```text
BFS
DFS
Greedy
A*
```

### Step 2 — Select Speed

Available speeds:

```text
Fast
Normal
Slow
```

### Step 3 — Create a Maze

You can:

* Draw walls manually
* Generate Random Walls
* Generate a Perfect Maze
* Randomize Start/Goal

### Step 4 — Solve

Click:

```text
Solve
```

The selected algorithm will explore the maze and visually display the search process.

### Step 5 — Compare Algorithms

Click:

```text
Compare All
```

The application compares all four algorithms and displays their performance.

### Step 6 — Save Results

Click:

```text
Save Results
```

to export the collected performance data as a CSV file.

---

##  Working Process

```text
Start Application
       ↓
Create Maze
       ↓
Select Algorithm
       ↓
Select Speed
       ↓
Run Search Algorithm
       ↓
Explore Maze
       ↓
Find Goal
       ↓
Generate Final Path
       ↓
Display Statistics
       ↓
Compare / Save Results
```

---

##  Algorithm Comparison

| Algorithm | Shortest Path | Heuristic | Main Idea              |
| --------- | ------------- | --------- | ---------------------- |
| BFS       | ✅ Yes         | ❌ No      | Explore level by level |
| DFS       | ❌ No          | ❌ No      | Explore deeply         |
| Greedy    | ❌ No          | ✅ Yes     | Move toward goal       |
| A*        | ✅ Yes*        | ✅ Yes     | Cost + heuristic       |

`*` A* provides the shortest path when its heuristic is appropriate for the grid-cost model used here.

---

##  Project Objectives

The main objectives of this project are:

1. To understand AI search algorithms.
2. To visualize how search algorithms explore a maze.
3. To compare BFS, DFS, Greedy and A*.
4. To analyze execution time and nodes explored.
5. To understand heuristic-based search.
6. To create an interactive AI-based GUI application.

---

##  Learning Outcomes

After completing this project, we learned:

* How search algorithms work
* Difference between uninformed and informed search
* How BFS guarantees the shortest path
* Why DFS may produce a longer path
* How heuristics are used in Greedy and A*
* How to visualize algorithms using Tkinter
* How to collect and compare algorithm performance
* How to export experimental results

---

##  Future Improvements

Possible future improvements include:

* Add Dijkstra's Algorithm
* Add IDDFS
* Add diagonal movement
* Add custom maze size
* Add maze import/export
* Add algorithm complexity analysis
* Add graphical performance charts
* Add multiple heuristic options
* Add sound effects and animations
* Add automatic benchmark testing

---

##  Project Type

**Artificial Intelligence / Search Algorithm Project**

Built for educational purposes to demonstrate maze solving and search algorithm visualization.

---

##  Conclusion

**AI Maze Solver Pro** provides an interactive way to understand and compare different AI search algorithms.

By visualizing the explored cells, final path, execution time, number of explored nodes, and path length, users can easily understand the practical differences between **BFS, DFS, Greedy Best-First Search, and A***.
