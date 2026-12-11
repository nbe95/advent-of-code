"""Advent of Code - 2026-12-11"""

import sys

from logistics import backtrack_inputs, run_instructions


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        instructions: list[str] = handle.readlines()
        print(f"Read {len(instructions)} software instructions.")

        location: int = run_instructions(2026, instructions)
        print(f"Item 2026 is at location {location}.")

        num_locations: int = backtrack_inputs(2026, instructions)
        print(f"Item 2026 can be reached from exactly {num_locations} locations.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
