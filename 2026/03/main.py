"""Advent of Code - 2026-12-03"""

import sys

from treemap import TreeMap


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        tree_map = TreeMap.from_lines(handle.readlines())
        print(f"Read map consisting of {len(tree_map.trees)} trees.")

        squares: int = tree_map.count_squares()
        print(f"Map contains {squares} squares of trees.")

        rotated: int = tree_map.count_rotated_squares()
        print(f"Map contains {rotated} rotated squares of trees.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
