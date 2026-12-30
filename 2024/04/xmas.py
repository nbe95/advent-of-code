from common.constants import DIAGONALS, DIRECTIONS
from common.coordinates import add_xy
from common.grid import Grid


def find_plain(grid: Grid[str], target: str = "XMAS") -> int:
    occurrences: int = 0
    for start in grid.find_iter(target[0]):
        for direction in (DIRECTIONS | DIAGONALS).values():
            positions: list[tuple[int, int]] = [
                (start[0] + direction[0] * l, start[1] + direction[1] * l)
                for l in range(len(target))
            ]
            if all(grid.get(*positions[index]) == target[index] for index in range(len(target))):
                occurrences += 1
    return occurrences


def find_xmas(grid: Grid[str]) -> int:
    occurrences: int = 0

    # Order of diagonals matters!
    diagonals: list[tuple[int, int]] = [DIAGONALS[d] for d in ("tr", "br", "bl", "tl")]

    # Fetch every "A" and check surroundings
    for middle in grid.find_iter("A"):
        neighbors_str: str = "".join(
            grid.get(*add_xy(middle, direction)) or "" for direction in diagonals
        )

        # Check neighbor cells: We need exactly 2xM and 2xS
        if len(neighbors_str) != 4:
            continue

        if neighbors_str.count("M") != 2 or neighbors_str.count("S") != 2:
            continue

        # Check cross order: We need "MAS"x"MAS", not "MAM"x"SAS"
        if "SMS" not in neighbors_str and "MSM" not in neighbors_str:
            occurrences += 1

    return occurrences
