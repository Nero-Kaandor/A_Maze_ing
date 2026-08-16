import os

from interfaces.config_loader import Config
from mazegen import MazeGenerator
from views.display_maze import RendererASCII


# ---------------------------------------------------------------------------
# Maze controller
# ---------------------------------------------------------------------------

class MazeController:
    """Control maze generation and user interaction."""

    def __init__(
        self,
        config: Config | None = None,
        width: int = 25,
        height: int = 20,
        seed: int | None = 42,
        output_file: str = "default_maze.txt",
        perfect: bool = True,
        entry: tuple[int, int] = (0, 0),
        exit_point: tuple[int, int] | None = None,
    ) -> None:
        """Initialize the maze controller."""
        if config:
            self.width = config.width
            self.height = config.height
            self.seed = config.seed
            self.output_file = config.output_file
            self.perfect = config.perfect
            self.entry = config.entry
            self.exit_point = config.exit
        else:
            self.width = width
            self.height = height
            self.seed = seed
            self.output_file = output_file
            self.perfect = perfect
            self.entry = entry
            self.exit_point = (
                exit_point
                if exit_point
                else (width - 1, height - 1)
            )

        self.show_path: bool = False
        self.wall_color: str = "reset"
        self.pattern_color: str = "magenta"
        self.maze: MazeGenerator | None = None
        self.path: list[tuple[int, int]] = []

    # -----------------------------------------------------------------------
    # Maze generation
    # -----------------------------------------------------------------------

    def generate_new_maze(self) -> None:
        """Generate a new maze and compute the shortest path."""
        self.maze = MazeGenerator(
            self.width,
            self.height,
            seed=self.seed,
        )

        if self.width > 10 and self.height > 8:
            self.maze.embed_42()

        self.maze.generate_backtracking(
            self.entry[0],
            self.entry[1],
        )

        if not self.perfect:
            self.maze.apply_pacman_constraints()

        self.path = self.maze.solve_path(
            start=self.entry,
            end=self.exit_point,
        )

        self.maze.export_to_file(
            self.output_file,
            self.entry,
            self.exit_point,
        )

    # -----------------------------------------------------------------------
    # Rendering
    # -----------------------------------------------------------------------

    def render_current(self) -> None:
        """Render the current maze."""
        assert self.maze is not None

        os.system("cls" if os.name == "nt" else "clear")

        RendererASCII.display(
            self.maze,
            start=self.entry,
            end=self.exit_point,
            path=self.path,
            show_path=self.show_path,
            wall_color=self.wall_color,
            pattern_color=self.pattern_color,
        )

        print("\n--- INTERACTIVE MENU ---")
        print("[1] Generate a new maze")
        print(
            f"[2] {'Hide' if self.show_path else 'Show'} "
            "the shortest path"
        )
        print(
            "[3] Change wall color "
            f"(Current: {self.wall_color})"
        )
        print(
            "[4] Change '42' color "
            f"(Current: {self.pattern_color})"
        )
        print("[Q] Quit")

    # -----------------------------------------------------------------------
    # Interactive loop
    # -----------------------------------------------------------------------

    def run(self) -> None:
        """Run the interactive menu."""
        self.generate_new_maze()

        while True:
            self.render_current()

            choice = input(
                "\nChoose an option : "
            ).strip().lower()

            if choice == "1":
                if self.seed is not None:
                    self.seed += 1
                self.generate_new_maze()

            elif choice == "2":
                self.show_path = not self.show_path

            elif choice == "3":
                print(
                    "Available colors: "
                    "red, green, yellow, blue, "
                    "magenta, cyan, reset"
                )

                color = input(
                    "New wall color : "
                ).strip().lower()

                if color in RendererASCII.COLORS:
                    self.wall_color = color

            elif choice == "4":
                print(
                    "Available colors: "
                    "red, green, yellow, blue, "
                    "magenta, cyan, reset"
                )

                color = input(
                    "New '42' color: "
                ).strip().lower()

                if color in RendererASCII.COLORS:
                    self.pattern_color = color

            elif choice == "q":
                print("Goodbye!")
                break
