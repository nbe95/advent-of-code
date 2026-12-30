"""Advent of Code - 2024-12-06"""

from guard import count_guard_positions, count_possible_obstacles

from common import AocInput
from common.grid import Grid


def main() -> None:
    with AocInput() as input:
        grid: Grid[str] = Grid.from_str(input.read())
        print(f"Read {grid.width}x{grid.height} grid.")

        positions: int = count_guard_positions(grid)
        print(f"With this map, the guard visits {positions} distinct positions.")

        obstacles: int = count_possible_obstacles(grid)
        print(f"There are {obstacles} positions for an obstacle to produce an endless loop.")


if __name__ == "__main__":
    main()
