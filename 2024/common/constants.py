# fmt: off

# Helpers for simple directional lookups within a grid (top, right, bottom, left)
DIRECTIONS: dict[str, tuple[int, int]] = {
    "t": (0, -1),
    "r": (1, 0),
    "b": (0, 1),
    "l": (-1, 0)
}

DIAGONALS: dict[str, tuple[int, int]] = {
    "tr": (1, -1),
    "br": (1, 1),
    "bl": (-1, 1),
    "tl": (-1, -1)
}

OPPOSING_DIRECTIONS: dict[str, str] = {
    "t": "b",
    "r": "l",
    "b": "t",
    "l": "r"
}


# ASCII fun
BORDERS: dict[frozenset[str], str] = {
    frozenset("tl"): "┘",
    frozenset("tr"): "└",
    frozenset("bl"): "┐",
    frozenset("br"): "┌",
    frozenset("tb"): "│",
    frozenset("lr"): "─",
    frozenset("tlr"): "┴",
    frozenset("blr"): "┬",
    frozenset("tbl"): "┤",
    frozenset("tbr"): "├",
    frozenset("tblr"): "┼",
}

# Math stuff
INFINITY = float("inf")
