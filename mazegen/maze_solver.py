from collections import deque


class MazeSolver:
    """Solve a maze using breadth-first search."""

    @staticmethod
    def solve_path(
        maze,
        start: tuple[int, int] = (0, 0),
        end: tuple[int, int] | None = None,
    ) -> list[tuple[int, int]]:
        """Return the shortest path using breadth-first search."""

        if end is None:
            end = (maze.width - 1, maze.height - 1)

        queue = deque([[start]])
        visited = {start}

        directions = [
            ("N", (0, -1)),
            ("E", (1, 0)),
            ("S", (0, 1)),
            ("W", (-1, 0)),
        ]

        while queue:
            path = queue.popleft()
            cx, cy = path[-1]

            if (cx, cy) == end:
                return path

            current_cell = maze.get_cell(cx, cy)
            assert current_cell is not None

            for direction, (dx, dy) in directions:
                nx = cx + dx
                ny = cy + dy

                neighbor = maze.get_cell(nx, ny)

                if (
                    neighbor is not None
                    and not neighbor.is_42
                    and (nx, ny) not in visited
                    and not current_cell.walls.has_wall(direction)
                ):
                    visited.add((nx, ny))
                    queue.append(path + [(nx, ny)])

        return []

    @staticmethod
    def path_to_directions(
        path: list[tuple[int, int]],
    ) -> str:
        """Convert a path into a string of directions."""

        if len(path) < 2:
            return ""

        directions: list[str] = []

        for current, next_cell in zip(path, path[1:]):
            x1, y1 = current
            x2, y2 = next_cell

            if x2 > x1:
                directions.append("E")
            elif x2 < x1:
                directions.append("W")
            elif y2 > y1:
                directions.append("S")
            elif y2 < y1:
                directions.append("N")

        return "".join(directions)
