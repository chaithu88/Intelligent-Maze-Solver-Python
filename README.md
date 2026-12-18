# Intelligent Maze Solver (Python)

A Python + Pygame conversion of the uploaded React Maze Solver project.

## Features
- Kruskal maze generation using Disjoint Set Union (Union-Find)
- BFS, DFS, Dijkstra, A*, Greedy Best-First and Bidirectional BFS
- Animated visited-cell and final-path visualization
- Mouse controls to set start, target, draw walls and erase walls
- Light/dark theme toggle
- Explored-node count, path length and search execution time
- Keyboard shortcuts

## Requirements
- Python 3.9+
- Pygame 2.5+

NumPy is not required: this implementation uses native Python lists for the grid.

## Setup (Windows)
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Controls
Use the right-side buttons to select an algorithm or editing mode.

- Generate Random Maze: creates a maze using randomized Kruskal
- Solve Maze: runs the selected pathfinding algorithm
- Set Start / Set Target: click a grid cell
- Draw Walls / Erase Walls: click or drag across cells
- Clear Path: remove search coloring but preserve walls and endpoints
- Clear All: reset to an empty grid
- Toggle Light / Dark: change theme
- SPACE: solve
- G: generate maze
- C: clear all
- ESC: stop animation

## Project structure
```text
maze_solver_python/
├── main.py
├── config.py
├── maze.py
├── requirements.txt
├── algorithms/
│   ├── __init__.py
│   └── pathfinding.py
└── ui/
    ├── __init__.py
    ├── app.py
    └── widgets.py
```

## Algorithm notes
- BFS finds a shortest path in an unweighted grid.
- DFS explores deeply and does not guarantee a shortest path.
- Dijkstra finds a shortest path using nonnegative edge costs.
- A* uses Manhattan distance as its heuristic for four-direction movement.
- Greedy Best-First prioritizes heuristic distance and does not guarantee optimality.
- Bidirectional BFS searches from both endpoints.

The displayed search time measures the algorithm computation, not the animation time.
