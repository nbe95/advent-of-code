"""Advent of Code - 2026-12-10"""

import sys

from room import Room, parse_input
from room_junction import simplify


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        rooms: dict[str, Room] = parse_input(handle.read())
        print(f"Read {len(rooms)} room definitions.")

        steps: int = simplify(rooms, "T", 8)
        print(f"Total steps for room T after 8 recursive expansions is {steps}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
