import sys

from controllers.maze_controller import MazeController
from interfaces.config_loader import load_config


# ---------------------------------------------------------------------------
# Main application
# ---------------------------------------------------------------------------

def main() -> int:
    """Run the A-Maze-ing application."""

    # Check command-line arguments
    if len(sys.argv) != 2:
        print(
            "Error: expected exactly one configuration file.",
            file=sys.stderr,
        )
        print(
            "Usage: python3 a_maze_ing.py <config_file>.txt",
            file=sys.stderr,
        )
        return 1

    config_file = sys.argv[1]

    # Load configuration and start application
    try:
        config = load_config(config_file)
        controller = MazeController(config=config)
        controller.run()

    # Handle configuration errors
    except (ValueError, TypeError) as error:
        print(
            f"Error: invalid configuration: {error}",
            file=sys.stderr,
        )
        return 1

    # Handle missing configuration file
    except FileNotFoundError:
        print(
            f"Error: configuration file not found: {config_file}",
            file=sys.stderr,
        )
        return 1

    # Handle file system errors
    except OSError as error:
        print(
            f"Error: file operation failed: {error}",
            file=sys.stderr,
        )
        return 1

    # Handle unexpected errors
    except Exception as error:
        print(
            f"Error: unexpected application error: {error}",
            file=sys.stderr,
        )
        return 1

    return 0


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    sys.exit(main())
