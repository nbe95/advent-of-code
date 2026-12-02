"""Advent of Code - 2026-12-01"""

import math
import sys

from count import count_least_common, count_most_common


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        numbers: list[int] = [int(line) for line in handle.readlines()]
        print(f"Read {len(numbers)} numbers.")

        most = count_most_common(numbers, 3)
        print(f"IDs appearing most often: {most}. Their product is {math.prod(most)}.")

        least = count_least_common(numbers, 3)
        print(f"IDs appearing least often: {least}. Their product is {math.prod(least)}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
