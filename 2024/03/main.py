"""Advent of Code - 2024-12-03"""

from mul import filter_conditionals, multiply

from common.aoc import AocInput


def main() -> None:
    with AocInput() as input():
        memory: str = input.read()
        print(f"Loaded {len(memory)} chars of memory.")

        print(f"Sum of multiplied factors is {multiply(memory)}.")

        filtered: str = filter_conditionals(memory)
        print(f"Sum of multiplied factors with respect to conditionals is {multiply(filtered)}.")


if __name__ == "__main__":
    main()
