"""Advent of Code - 2026-12-02"""

import sys

from pattern import WaypointPattern


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        directions: str = handle.readline().strip()
        print(f"Read {len(directions)} directions.")

        pattern = WaypointPattern("roygbv")
        total: int = pattern.travel(directions)
        print(f"Traveled a total distance of {total}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
