"""Advent of Code - 2024-12-04"""

import sys

from xmas import find_plain, find_xmas

from common.grid import Grid


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        grid: Grid[str] = Grid.from_str(handle.read())
        print(f"Read {grid.width}x{grid.height} grid.")

        occurrences: int = find_plain(grid)
        print(f"XMAS occurs {occurrences} times.")

        occurrences = find_xmas(grid)
        print(f"X-MAS occurs {occurrences} times.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
