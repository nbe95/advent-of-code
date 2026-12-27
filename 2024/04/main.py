"""Advent of Code - 2024-12-04"""

from xmas import find_plain, find_xmas

from common.aoc import AocInput
from common.grid import Grid


def main() -> None:
    with AocInput() as input:
        grid: Grid[str] = Grid.from_str(input.read())
        print(f"Read {grid.width}x{grid.height} grid.")

        occurrences: int = find_plain(grid)
        print(f"XMAS occurs {occurrences} times.")

        occurrences = find_xmas(grid)
        print(f"X-MAS occurs {occurrences} times.")


if __name__ == "__main__":
    main()
