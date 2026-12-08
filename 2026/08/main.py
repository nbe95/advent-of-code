"""Advent of Code - 2026-12-08"""

import sys

from password import Password


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        password = Password.from_input(handle.readlines())
        print(f"Password generated from seed, start and length is: {password.generate()}")

        password.start += 100000000000000
        print(f"With huge start parameter, the password is: {password.generate_by_backtracking()}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
