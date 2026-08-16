# ---------------------------------------------------------------------------
# Wall management
# ---------------------------------------------------------------------------

class Walls:
    """Store the state of a cell's four walls."""

    def __init__(
        self,
        north: bool = True,
        east: bool = True,
        south: bool = True,
        west: bool = True,
    ) -> None:
        self.north = north
        self.east = east
        self.south = south
        self.west = west

    def remove_wall(self, direction: str) -> None:
        """Open the wall in the given direction."""
        if direction == "N":
            self.north = False
        elif direction == "E":
            self.east = False
        elif direction == "S":
            self.south = False
        elif direction == "W":
            self.west = False

    def has_wall(self, direction: str) -> bool:
        """Return whether a wall exists in the given direction."""
        mapping = {
            "N": self.north,
            "E": self.east,
            "S": self.south,
            "W": self.west,
        }
        return mapping.get(direction, True)


# ---------------------------------------------------------------------------
# Maze cell
# ---------------------------------------------------------------------------

class Cell:
    """Represent a single cell in the maze."""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.walls = Walls()
        self.visited = False
        self.is_42: str | None = None

    def mark_visited(self) -> None:
        """Mark the cell as visited."""
        self.visited = True

    def break_wall_to(self, neighbor: 'Cell', direction: str) -> None:
        """Remove the wall between this cell and a neighbor."""
        opposite_directions = {
            'N': 'S',
            'S': 'N',
            'E': 'W',
            'W': 'E',
        }
        self.walls.remove_wall(direction)
        neighbor.walls.remove_wall(opposite_directions[direction])

    def open_paths_count(self) -> int:
        """Return the number of open paths around the cell."""
        count = 0
        if not self.walls.north:
            count += 1
        if not self.walls.east:
            count += 1
        if not self.walls.south:
            count += 1
        if not self.walls.west:
            count += 1
        return count

    def is_dead_end(self) -> bool:
        """Return True if the cell is a dead end."""
        return self.open_paths_count() == 1

    def to_hex_digit(self) -> str:
        """
        Return the hexadecimal value encoding the cell walls.

        Bit 0 (1): North
        Bit 1 (2): East
        Bit 2 (4): South
        Bit 3 (8): West
        A value of 1 means the wall is present.
        """
        value = 0
        if self.walls.north:
            value |= (1 << 0)
        if self.walls.east:
            value |= (1 << 1)
        if self.walls.south:
            value |= (1 << 2)
        if self.walls.west:
            value |= (1 << 3)
        return format(value, 'x')  # Lowercase hexadecimal.
