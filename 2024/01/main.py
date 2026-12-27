"""Advent of Code - 2024-12-01"""

from lists import calc_distance_apart, calc_similarity_score, parse_input

from common.aoc import AocInput


def main() -> None:
    with AocInput() as input:
        left, right = parse_input(input.read())
        print(f"Read two lists with {len(left)}/{len(right)} numbers.")

        apart: int = calc_distance_apart(left, right)
        print(f"Both lists are {apart} steps apart.")

        similarity: int = calc_similarity_score(left, right)
        print(f"Their similarity score is {similarity}.")


if __name__ == "__main__":
    main()
