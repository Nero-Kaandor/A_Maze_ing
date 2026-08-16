import random

from .cell_walls import Cell
from .maze_exporter import MazeExporter
from .maze_solver import MazeSolver


class MazeGenerator:
    """Represent a maze and provide generation utilities."""

    def __init__(
        self,
        width: int,
        height: int,
        seed: int | None = None,
    ) -> None:
        self.width = width
        self.height = height
        self.grid = [
            [Cell(x, y) for y in range(height)]
            for x in range(width)
        ]

        if seed is not None:
            random.seed(seed)

    # -----------------------------------------------------------------------
    # Maze access
    # -----------------------------------------------------------------------

    def get_cell(
        self,
        x: int,
        y: int,
    ) -> Cell | None:
        """Return the cell at the given coordinates."""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[x][y]
        return None

    # -----------------------------------------------------------------------
    # 42 pattern
    # -----------------------------------------------------------------------

    def embed_42(self) -> bool:
        """Embed the 42 pattern at the center of the maze."""
        if self.width < 9 or self.height < 7:
            return False

        digit_4 = [
            [1, 0, 1],
            [1, 0, 1],
            [1, 1, 1],
            [0, 0, 1],
            [0, 0, 1],
        ]

        digit_2 = [
            [1, 1, 1],
            [0, 0, 1],
            [1, 1, 1],
            [1, 0, 0],
            [1, 1, 1],
        ]

        start_x = (self.width - 7) // 2
        start_y = (self.height - 5) // 2

        for dy in range(5):
            for dx in range(3):
                if digit_4[dy][dx]:
                    cell = self.get_cell(
                        start_x + dx,
                        start_y + dy,
                    )
                    if cell is not None:
                        cell.is_42 = "4"
                        cell.mark_visited()

        for dy in range(5):
            for dx in range(3):
                if digit_2[dy][dx]:
                    cell = self.get_cell(
                        start_x + 4 + dx,
                        start_y + dy,
                    )
                    if cell is not None:
                        cell.is_42 = "2"
                        cell.mark_visited()

        return True

    # -----------------------------------------------------------------------
    # DFS generation
    # -----------------------------------------------------------------------

    def get_unvisited_neighbors(
        self,
        cell: Cell,
    ) -> list[tuple[Cell, str]]:
        """Return the unvisited neighbours of a cell."""
        neighbors: list[tuple[Cell, str]] = []

        directions = [
            ("N", (0, -1)),
            ("E", (1, 0)),
            ("S", (0, 1)),
            ("W", (-1, 0)),
        ]

        for direction, (dx, dy) in directions:
            neighbor = self.get_cell(
                cell.x + dx,
                cell.y + dy,
            )

            if neighbor is not None and not neighbor.visited:
                neighbors.append((neighbor, direction))

        return neighbors

    def generate_backtracking(
        self,
        start_x: int = 0,
        start_y: int = 0,
    ) -> None:
        """Generate a perfect maze using depth-first search."""
        stack: list[Cell] = []

        current = self.get_cell(start_x, start_y)
        assert current is not None

        current.mark_visited()
        stack.append(current)

        while stack:
            current = stack[-1]
            neighbors = self.get_unvisited_neighbors(current)

            if not neighbors:
                stack.pop()
                continue

            neighbor, direction = random.choice(neighbors)

            current.break_wall_to(
                neighbor,
                direction,
            )

            neighbor.mark_visited()
            stack.append(neighbor)

    # -----------------------------------------------------------------------
    # Pac-Man mode
    # -----------------------------------------------------------------------

    def make_imperfect(
        self,
        extra_open_ratio: float = 0.1,
    ) -> None:
        """Open a percentage of internal walls."""
        internal_walls: list[tuple[Cell, Cell, str]] = []

        directions = [
            ("E", (1, 0)),
            ("S", (0, 1)),
        ]

        for x in range(self.width):
            for y in range(self.height):
                cell = self.get_cell(x, y)

                if cell is None or cell.is_42:
                    continue

                for direction, (dx, dy) in directions:
                    neighbor = self.get_cell(
                        x + dx,
                        y + dy,
                    )

                    if (
                        neighbor is not None
                        and not neighbor.is_42
                        and cell.walls.has_wall(direction)
                    ):
                        internal_walls.append(
                            (cell, neighbor, direction)
                        )

        count = int(len(internal_walls) * extra_open_ratio)

        for cell, neighbor, direction in random.sample(
            internal_walls,
            min(count, len(internal_walls)),
        ):
            cell.break_wall_to(
                neighbor,
                direction,
            )

    def remove_dead_ends(self) -> None:
        """Remove dead ends by opening additional walls."""
        directions = [
            ("N", (0, -1)),
            ("E", (1, 0)),
            ("S", (0, 1)),
            ("W", (-1, 0)),
        ]

        while True:
            dead_ends: list[Cell] = []

            for x in range(self.width):
                for y in range(self.height):
                    cell = self.get_cell(x, y)

                    if (
                        cell is not None
                        and cell.is_dead_end()
                        and not cell.is_42
                    ):
                        dead_ends.append(cell)

            if not dead_ends:
                return

            for cell in dead_ends:
                candidates: list[tuple[Cell, str]] = []

                for direction, (dx, dy) in directions:
                    neighbor = self.get_cell(
                        cell.x + dx,
                        cell.y + dy,
                    )

                    if (
                        neighbor is not None
                        and cell.walls.has_wall(direction)
                    ):
                        candidates.append(
                            (neighbor, direction)
                        )

                if candidates:
                    neighbor, direction = random.choice(candidates)
                    cell.break_wall_to(
                        neighbor,
                        direction,
                    )

    def apply_pacman_constraints(self) -> None:
        """Apply Pac-Man specific maze constraints."""
        directions = [
            ("N", (0, -1)),
            ("E", (1, 0)),
            ("S", (0, 1)),
            ("W", (-1, 0)),
        ]

        center = (
            self.width // 2,
            self.height // 2,
        )

        key_points = [
            (0, 0),
            (self.width - 1, 0),
            (0, self.height - 1),
            (self.width - 1, self.height - 1),
            center,
        ]

        for x, y in key_points:
            cell = self.get_cell(x, y)

            if cell is None:
                continue

            open_count = cell.open_paths_count()

            if open_count >= 2:
                continue

            candidates: list[tuple[Cell, str]] = []

            for direction, (dx, dy) in directions:
                neighbor = self.get_cell(
                    x + dx,
                    y + dy,
                )

                if (
                    neighbor is not None
                    and cell.walls.has_wall(direction)
                ):
                    candidates.append(
                        (neighbor, direction)
                    )

            random.shuffle(candidates)

            for neighbor, direction in candidates[:2 - open_count]:
                cell.break_wall_to(
                    neighbor,
                    direction,
                )

        for x in range(self.width):
            for y in range(self.height):
                cell = self.get_cell(x, y)

                if cell is None or not cell.is_42:
                    continue

                for direction, (dx, dy) in directions:
                    neighbor = self.get_cell(
                        x + dx,
                        y + dy,
                    )

                    if (
                        neighbor is not None
                        and not neighbor.is_42
                        and cell.walls.has_wall(direction)
                    ):
                        cell.break_wall_to(
                            neighbor,
                            direction,
                        )
                        break

        self.make_imperfect(extra_open_ratio=0.15)
        self.remove_dead_ends()

    # -----------------------------------------------------------------------
    # Solver
    # -----------------------------------------------------------------------

    def solve_path(
        self,
        start: tuple[int, int] = (0, 0),
        end: tuple[int, int] | None = None,
    ) -> list[tuple[int, int]]:
        """Return the shortest path through the maze."""
        return MazeSolver.solve_path(
            self,
            start,
            end,
        )

    def path_to_directions(
        self,
        path: list[tuple[int, int]],
    ) -> str:
        """Convert a path into directions."""
        return MazeSolver.path_to_directions(path)

    # -----------------------------------------------------------------------
    # Export
    # -----------------------------------------------------------------------

    def export_to_file(
        self,
        filename: str,
        entry: tuple[int, int],
        exit_point: tuple[int, int],
    ) -> None:
        """Export the maze to a file."""
        MazeExporter.export_to_file(
            self,
            filename,
            entry,
            exit_point,
        )
