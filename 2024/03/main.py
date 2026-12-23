"""Advent of Code - 2024-12-03"""

import sys

from mul import filter_conditionals, multiply


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        memory: str = handle.read()
        print(f"Loaded {len(memory)} chars of memory.")

        print(f"Sum of multiplied factors is {multiply(memory)}.")

        filtered: str = filter_conditionals(memory)
        print(f"Sum of multiplied factors with respect to conditionals is {multiply(filtered)}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
