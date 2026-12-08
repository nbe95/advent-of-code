"""Advent of Code - 2026-12-07"""

import sys

from shovel import ShovelGraph


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        lines: list[str] = [l.strip() for l in handle.readlines()]
        print(f"Read instructions consisting of {len(lines)} lines.")

        sg = ShovelGraph.from_lines(lines)
        print(f"We found a shovel! It is at {sg.resolve_recursive()}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
