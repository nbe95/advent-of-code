"""Advent of Code - 2026-12-05"""

import sys

from microwave import get_possible_numbers, parse_buttons


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        buttons: set[str] = parse_buttons(handle.readline())
        print(f"Read input buttons: {buttons}")

        possible: set[int] = get_possible_numbers(buttons, 3)
        print(
            f"There are {len(possible)} possible numbers with 3 button presses. "
            f"Their sum ist {sum(possible)}"
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
