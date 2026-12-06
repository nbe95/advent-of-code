"""Advent of Code - 2026-12-05"""

import sys

from microwave import FancyMicrowave, get_all_possible_numbers, get_possible_numbers


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        buttons: set[str] = FancyMicrowave.parse_buttons(handle.readline())
        print(f"Read input buttons: {buttons}")

        possible_with_3: set[int] = get_possible_numbers(buttons, 3)
        print(
            f"There are {len(possible_with_3)} possible numbers with 3 button presses. "
            f"Their sum ist {sum(possible_with_3)}"
        )

        possible_with_any: set[int] = get_all_possible_numbers(buttons)
        print(
            f"There are {len(possible_with_any)} possible numbers using any button presses. "
            f"Their sum ist {sum(possible_with_any)}"
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
