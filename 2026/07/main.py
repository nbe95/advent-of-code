"""Advent of Code - 2026-12-07"""

import sys

from shovel import ShovelInstructions


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        lines: list[str] = [line.strip() for line in handle.readlines()]
        print(f"Read instructions consisting of {len(lines)} lines.")

        si = ShovelInstructions.from_lines(lines)
        print(f"We found a shovel! It is at {si.resolve_recursive()}.")
        print(f"We also found X! It is at {si.resolve_linear('X')}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
