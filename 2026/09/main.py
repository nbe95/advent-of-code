"""Advent of Code - 2026-12-09"""

import sys

from mainboard import Mainboard


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        mb: Mainboard = Mainboard.from_str(handle.read())
        obstructions: int = mb.count("#")
        damaged: int = mb.count(".")
        print(f"Got a mainboard with {obstructions} obstructions and {damaged} damaged traces.")

        mb.solve_by_deduction()

        damaged = mb.count(".")
        print_time: int = mb.calc_print_time()
        print(f"After solving by deduction, the board is left with {damaged} damaged traces.")
        print(f"Total printing time for this board is {print_time} ms.")

        mb.solve_all()
        print_time = mb.calc_print_time()
        print(f"After solving all cells, the board's total printing time is {print_time} ms.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
