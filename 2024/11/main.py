"""Advent of Code - 2024-12-11"""

from stone import blink_brute_force, blink_with_cache, parse_input

from common import AocInput


def main() -> None:
    with AocInput() as input:
        numbers: list[int] = parse_input(input.read())
        print(f"Got {len(numbers)} stones with numbers: {numbers}")

        total: int = len(blink_brute_force(numbers, 25))
        print(f"After blinking 25 times, there are {total} stones.")

        total = blink_with_cache(numbers, 75)
        print(f"After blinking 75 times, there are {total} stones.")


if __name__ == "__main__":
    main()
