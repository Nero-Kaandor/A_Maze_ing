*This activity has been created as part of the 42 curriculum by catsin-k and veseker.*

# A-Maze-ing

## Description

A-Maze-ing is a Python project developed as part of the 42 curriculum. The
objective is to generate, display, solve and export mazes while respecting
the project specifications.

The application supports perfect and Pac-Man-style imperfect mazes,
embeds the required "42" pattern when possible, computes the shortest path
between the entry and exit, displays the maze in the terminal using ASCII,
and exports the maze using the hexadecimal format required by the subject.

The project also provides a reusable `mazegen` Python package centered on
the `MazeGenerator` class.

---

## Features

- Generate perfect mazes using Recursive Backtracking (DFS)
- Generate imperfect mazes with additional loops and Pac-Man constraints
- Embed the "42" pattern inside the maze
- Compute the shortest path using Breadth-First Search (BFS)
- Display the maze in ASCII
- Load and validate parameters from a configuration file
- Export the maze in hexadecimal format
- Interactive terminal interface
- Reusable `mazegen` Python package
- Flake8 and MyPy compliant

---

## Project Structure

```text
A-Maze-ing/
├── controllers/
│   ├── __init__.py
│   └── maze_controller.py       # Application controller
├── interfaces/
│   ├── __init__.py
│   └── config_loader.py         # Configuration loader
├── mazegen/
│   ├── __init__.py              # Public package interface
│   ├── cell_walls.py            # Cell and Walls classes
│   ├── maze_exporter.py         # Maze export
│   ├── maze_generator.py        # Generation and Pac-Man logic
│   └── maze_solver.py           # BFS solver
├── views/
│   ├── __init__.py
│   └── display_maze.py          # ASCII renderer
├── a_maze_ing.py                # Application entry point
├── config.txt                   # Example configuration
├── output_maze.txt              # Example/generated output
├── Makefile
├── LICENSE.md
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

# Instructions

## Requirements

- Python 3.10 or later
- pip

Install the development dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

The application requires exactly one configuration file.

Using the provided configuration:

```bash
python3 a_maze_ing.py config.txt
```

or:

```bash
make
```

or:

```bash
make run
```

The program does not create a fallback configuration when the configuration
file is missing or invalid. Errors are reported clearly and the application
exits with a non-zero status.

For example:

```bash
python3 a_maze_ing.py
```

returns an error because exactly one configuration file is required.

---

## Makefile

| Command | Description |
|---------|-------------|
| `make` | Run the application. |
| `make run` | Run the application. |
| `make flake8` | Check the source code with Flake8. |
| `make mypy` | Perform static type checking with MyPy. |
| `make lint` | Run Flake8 and MyPy. |
| `make test` | Execute the test suite with Pytest. |
| `make clean` | Remove Python cache files. |
| `make fclean` | Remove cache files and generated files. |
| `make re` | Clean the project and run it again. |

---

# Configuration File

The configuration file contains one `KEY=VALUE` pair per line.

Example:

```text
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
```

### Configuration parameters

| Key | Required | Description |
|-----|----------|-------------|
| `WIDTH` | Yes | Maze width in cells |
| `HEIGHT` | Yes | Maze height in cells |
| `ENTRY` | Yes | Entry coordinates |
| `EXIT` | Yes | Exit coordinates |
| `OUTPUT_FILE` | Yes | Output file path |
| `PERFECT` | Yes | `True` for a perfect maze, `False` for Pac-Man-style mode |
| `SEED` | No | Random seed for reproducible generation |

Comments can be added with `#`.

Example:

```text
# Maze configuration
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
```

The entry and exit coordinates must be inside the maze and must be different.

---

# Maze Generation

## Perfect Maze

Perfect mazes are generated using Recursive Backtracking, an implementation
of Depth-First Search (DFS).

The algorithm starts from the entry cell, explores unvisited neighbours,
removes the wall between the current cell and the selected neighbour, and
uses a stack to backtrack when no unvisited neighbour remains.

This produces a connected maze without loops.

## Pac-Man Mode

When `PERFECT=False`, additional operations are applied after the DFS
generation:

1. Ensure key areas such as corners and the centre have open paths.
2. Connect the "42" pattern to the rest of the maze.
3. Open additional internal walls to create loops.
4. Remove remaining dead ends.

This produces a less restrictive maze suitable for a Pac-Man-style layout.

---

# Pathfinding

The shortest path is computed using Breadth-First Search (BFS).

Because every movement between adjacent cells has the same cost, BFS can
find a shortest path by exploring the maze level by level.

The resulting path is converted into directions:

```text
N = North
E = East
S = South
W = West
```

---

# Output File

The generated output file contains:

1. The maze grid encoded using hexadecimal characters.
2. A blank line.
3. The entry coordinates.
4. The exit coordinates.
5. The shortest path as a sequence of `N`, `E`, `S` and `W`.

The exact output format follows the project subject.

---

# Reusable `mazegen` Module

The reusable part of the project is the `mazegen` package.

Its public entry point is:

```python
from mazegen import MazeGenerator
```

The package is independent from the application's controller, configuration
loader and terminal renderer.

## Basic Usage

```python
from mazegen import MazeGenerator

maze = MazeGenerator(
    width=20,
    height=15,
    seed=42,
)

maze.generate_backtracking()

path = maze.solve_path()

print(path)
```

## Accessing the Maze

```python
cell = maze.get_cell(0, 0)

if cell is not None:
    print(cell.walls.north)
```

The maze dimensions are available through:

```python
print(maze.width)
print(maze.height)
```

## Computing a Path

```python
path = maze.solve_path(
    start=(0, 0),
    end=(19, 14),
)

directions = maze.path_to_directions(path)

print(directions)
```

The `seed` parameter can be used to reproduce the same maze generation.

## Public API

The main reusable class is:

```python
MazeGenerator
```

It provides the main operations needed to generate and solve a maze,
including maze access, generation, pathfinding and export.

---

# Package Installation

The project uses `pyproject.toml` to build the reusable `mazegen` package.

Build the package with:

```bash
python3 -m build
```

This creates distribution files such as:

```text
mazegen-1.0.0-py3-none-any.whl
mazegen-1.0.0.tar.gz
```

Install the wheel with:

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

Then another Python project can use:

```python
from mazegen import MazeGenerator
```

---

# Architecture

The application uses an architecture inspired by MVC.

```text
                         MazeController
                           Controller
                          /           \
                         /             \
                        ▼               ▼
                ConfigLoader       MazeGenerator
                 Interface             Model
                                      /     \
                                     /       \
                                    ▼         ▼
                             MazeSolver   MazeExporter
                                BFS          Export

                              RendererASCII
                                   View
                                    │
                                    ▼
                                Terminal
```

The architecture is not a strict MVC implementation.

- `MazeGenerator` contains the maze model and generation logic.
- `Cell` and `Walls` represent the maze structure.
- `MazeSolver` handles BFS pathfinding.
- `MazeExporter` handles output file generation.
- `RendererASCII` handles terminal display.
- `MazeController` coordinates the application.
- `ConfigLoader` handles external configuration input.

---

# Team and Project Management

## Team Members

### catsin-k

Main responsibilities:

- Interface and application integration

- Configuration integration
- Project structure and refactoring
- Documentation
- Packaging integration

### veseker

Main responsibilities:

- Maze generation algorithms
- Controller
- DFS generation
- Pac-Man maze logic
- Pathfinding algorithm

- Project structure and refactoring

Both members participated in integration, debugging and project decisions.

---

## Planning

The project was developed by separating the application into several
responsibilities: configuration, controller, maze generation, pathfinding,
export and display.

The project was then refactored to make `mazegen` reusable as an independent
Python package.

The final refactoring separated the main responsibilities into dedicated
modules while keeping `MazeGenerator` as the main public entry point.

---

## What Worked Well

- Separating maze generation from pathfinding.
- Using DFS for maze generation and BFS for shortest-path resolution.
- Keeping the terminal renderer independent from the generation logic.
- Making `MazeGenerator` reusable through a dedicated Python package.
- Using Flake8 and MyPy during development.

---

## What Could Be Improved

The initial implementation grouped several responsibilities together.
Refactoring the project later made the architecture clearer, but defining
the reusable package structure earlier would have reduced the amount of
refactoring required.

The planning and distribution of tasks could also be improved for future
projects.

---

# Tools

- Python 3
- Git
- GitHub
- Visual Studio Code
- Flake8
- MyPy
- Pytest
- Make

---

# Resources

## Python and Packaging

- [Python Documentation](https://docs.python.org/3/)
- [DataCamp](https://www.datacamp.com/fr)
- [GeeksforGeeks](https://www.geeksforgeeks.org)


- [Python Packaging User Guide](https://packaging.python.org/)

- [Flake8 Documentation](https://flake8.pycqa.org/)

- [MyPy Documentation](https://mypy.readthedocs.io/)

## Maze and Algorithms

- [Maze generation article](https://www.ilay.org/yann/articles/maze/)
- [Résolution de labyrinthe — Wikipédia](https://fr.wikipedia.org/wiki/Résolution_de_labyrinthe)
- [Maze — B-Bischoff](https://www.b-bischoff.fr/maze/)
- *Mazes for Programmers* — Jamis Buck

---

# AI Usage

AI tools were used as development assistance during the project.

They were used for:

- understanding and discussing project;
- explaining DFS and BFS concepts;
- assisting with error handling;

The suggestions were reviewed and adapted by the team. The final code,
architecture and technical decisions were tested and validated by the team.
