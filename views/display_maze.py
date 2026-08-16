# ---------------------------------------------------------------------------
# ASCII maze renderer
# ---------------------------------------------------------------------------

class RendererASCII:
    """Render the maze as ASCII in the terminal."""

    COLORS = {
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "bold": "\033[1m",
        "reset": "\033[0m",
    }

    # -----------------------------------------------------------------------
    # Maze rendering
    # -----------------------------------------------------------------------

    @staticmethod
    def render(
        maze,
        start: tuple[int, int],
        end: tuple[int, int],
        path: list[tuple[int, int]] | None = None,
        show_path: bool = False,
        wall_color: str = "reset",
        pattern_color: str = "magenta",
        path_color: str = "green",
    ) -> str:
        """Return the maze as an ASCII string."""
        path = path or []
        path_set = set(path)

        c_wall = RendererASCII.COLORS.get(
            wall_color,
            RendererASCII.COLORS["reset"],
        )
        c_pattern = RendererASCII.COLORS.get(
            pattern_color,
            RendererASCII.COLORS["reset"],
        )
        c_path = RendererASCII.COLORS.get(
            path_color,
            RendererASCII.COLORS["green"],
        )
        c_red = RendererASCII.COLORS["red"]
        c_bold = RendererASCII.COLORS["bold"]
        c_reset = RendererASCII.COLORS["reset"]

        lines: list[str] = []

        # Maze rows
        for y in range(maze.height):
            top_line = ""

            for x in range(maze.width):
                cell = maze.get_cell(x, y)
                assert cell is not None

                wall_str = "+---" if cell.walls.north else "+   "
                top_line += f"{c_wall}{wall_str}{c_reset}"

            top_line += f"{c_wall}+{c_reset}"
            lines.append(top_line)

            mid_line = ""

            for x in range(maze.width):
                cell = maze.get_cell(x, y)
                assert cell is not None

                left_wall = "|" if cell.walls.west else " "

                # Entry point: red "S"
                if (x, y) == start:
                    content = f"{c_bold}{c_red} S {c_reset}"

                # Exit point: red "E"
                elif (x, y) == end:
                    content = f"{c_bold}{c_red} E {c_reset}"

                # "42" pattern: bold magenta
                elif cell.is_42:
                    content = (
                        f"{c_pattern} "
                        f"{c_bold}{cell.is_42}"
                        f"{c_reset} "
                    )

                # Shortest path: green bold dot
                elif show_path and (x, y) in path_set:
                    content = f"{c_path} ● {c_reset}"

                # Empty cell
                else:
                    content = "   "

                mid_line += (
                    f"{c_wall}{left_wall}"
                    f"{c_reset}{content}"
                )

            last_cell = maze.get_cell(
                maze.width - 1,
                y,
            )
            assert last_cell is not None

            right_wall = (
                "|" if last_cell.walls.east else " "
            )
            mid_line += f"{c_wall}{right_wall}{c_reset}"

            lines.append(mid_line)

        # Bottom border
        bottom_line = ""

        for x in range(maze.width):
            cell = maze.get_cell(
                x,
                maze.height - 1,
            )
            assert cell is not None

            wall_str = (
                "+---" if cell.walls.south else "+   "
            )
            bottom_line += f"{c_wall}{wall_str}{c_reset}"

        bottom_line += f"{c_wall}+{c_reset}"
        lines.append(bottom_line)

        return "\n".join(lines)

    # -----------------------------------------------------------------------
    # Display
    # -----------------------------------------------------------------------

    @staticmethod
    def display(
        maze,
        start: tuple[int, int],
        end: tuple[int, int],
        path: list[tuple[int, int]] | None = None,
        show_path: bool = False,
        wall_color: str = "reset",
        pattern_color: str = "magenta",
        path_color: str = "green",
    ) -> None:
        """Display the maze in the terminal."""
        print(
            RendererASCII.render(
                maze,
                start,
                end,
                path,
                show_path,
                wall_color,
                pattern_color,
                path_color,
            )
        )
