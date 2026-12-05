"""Advent of Code - 2026-12-03"""

import sys

from treemap import TreeMap


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        map = TreeMap.from_lines(handle.readlines())
        print(f"Read map consisting of {len(map.trees)} trees.")

        squares: int = map.count_squares()
        print(f"Map contains {squares} squares of trees.")

        rotated: int = map.count_rotated_squares()
        print(f"Map contains {rotated} rotated squares of trees.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
