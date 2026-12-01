"""Advent of Code - 2026-12-01"""

import math
import sys

from count import count_most_often


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        numbers: list[int] = [int(line) for line in handle.readlines()]

        most_often = count_most_often(numbers, 3)
        print(f"Read {len(numbers)} numbers.")
        print(f"IDs appearing most often: {most_often}. Their product is {math.prod(most_often)}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
