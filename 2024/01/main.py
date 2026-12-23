"""Advent of Code - 2024-12-01"""

import sys

from lists import calc_distance_apart, calc_similarity_score, parse_input


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        left, right = parse_input(handle.read())
        print(f"Read two lists with {len(left)}/{len(right)} numbers.")

        apart: int = calc_distance_apart(left, right)
        print(f"Both lists are {apart} steps apart.")

        similarity: int = calc_similarity_score(left, right)
        print(f"Their similarity score is {similarity}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
