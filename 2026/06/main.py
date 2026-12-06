"""Advent of Code - 2026-12-06"""

import sys

from grid import LightGrid


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        grid: LightGrid = LightGrid.from_lines(handle.readlines())

        print(
            f"Read light grid consisting of {grid.num_lights} lights and "
            f"{grid.num_connections} connections between them."
        )
        print(f"The node in the grid's center is {grid.get_center()}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
