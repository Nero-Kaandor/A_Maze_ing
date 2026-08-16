from dataclasses import dataclass

REQUIRED_KEYS = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
}


@dataclass
class Config:
    """Represents the maze configuration."""

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None = None


def parse_coords(value: str) -> tuple[int, int]:
    """Convert a string 'x,y' into a tuple of coordinates."""

    parts = value.split(",")

    if len(parts) != 2:
        raise ValueError(f"Invalid coordinates: {value}")

    return int(parts[0]), int(parts[1])


def load_config(filename: str) -> Config:
    """Load a configuration file and return a Config object."""

    values: dict[str, str] = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                raise ValueError(f"Invalid configuration line: {line}")

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()

            if key in values:
                raise ValueError(f"Duplicate key: {key}")

            values[key] = value

    missing = REQUIRED_KEYS - values.keys()

    if missing:
        raise ValueError(
            f"Missing configuration keys: {', '.join(sorted(missing))}"
        )

    return Config(
        width=int(values["WIDTH"]),
        height=int(values["HEIGHT"]),
        entry=parse_coords(values["ENTRY"]),
        exit=parse_coords(values["EXIT"]),
        output_file=values["OUTPUT_FILE"],
        perfect=values["PERFECT"].lower() == "true",
        seed=int(values["SEED"]) if "SEED" in values else None,
    )
