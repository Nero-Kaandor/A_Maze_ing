from .maze_solver import MazeSolver


class MazeExporter:
    """Export a maze to the required output format."""

    @staticmethod
    def export_to_file(
        maze,
        filename: str,
        entry: tuple[int, int],
        exit_point: tuple[int, int],
    ) -> None:
        """Export the maze to a text file."""

        path_coords = MazeSolver.solve_path(
            maze,
            start=entry,
            end=exit_point,
        )

        path_str = MazeSolver.path_to_directions(
            path_coords
        )

        with open(filename, "w", encoding="utf-8") as file:

            # Maze grid
            for y in range(maze.height):
                row: list[str] = []

                for x in range(maze.width):
                    cell = maze.get_cell(x, y)
                    assert cell is not None
                    row.append(cell.to_hex_digit())

                file.write("".join(row) + "\n")

            # Blank line
            file.write("\n")

            # Entry
            file.write(
                f"{entry[0]},{entry[1]}\n"
            )

            # Exit
            file.write(
                f"{exit_point[0]},{exit_point[1]}\n"
            )

            # Shortest path
            file.write(f"{path_str}\n")
