"""Advent of Code - 2026-12-02"""

import sys

from robot import Robot


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        directions: str = handle.readline().strip()
        print(f"Read {len(directions)} directions.")

        robot = Robot("roygbv")
        total: int = robot.travel(directions)
        print(f"Traveled a total distance of {total}.")

        longest: int = robot.travel_with_longest_path(directions)[0]
        print(f"Longest possible path covers a total of {longest}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
