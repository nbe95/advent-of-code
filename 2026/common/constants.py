# fmt: off

# Helpers for simple directional lookups within a grid (top, right, bottom, left)
DIRECTIONS: dict[str, tuple[int, int]] = {
    "t": (0, -1),
    "r": (1, 0),
    "b": (0, 1),
    "l": (-1, 0)
}

OPPOSING_DIRECTIONS: dict[str, str] = {
    "t": "b",
    "r": "l",
    "b": "t",
    "l": "r"
}

# Math stuff
INFINITY = float("inf")
