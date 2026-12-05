"""Advent of Code - 2026-12-04"""

import sys

from barcode import Barcode


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        lines: list[str] = [line.strip() for line in handle.readlines()]

        total: int = 0
        for barcode in [Barcode(line) for line in lines]:
            instr: int = barcode.get_min_instr_length()
            print(f"Fewest number of instructions for barcode '{barcode.code}' is {instr}.")
            total += instr
        print(f"Total sum of all instructions is {total}.\n")

        very_long: Barcode = Barcode("".join(lines))
        print(
            "Fewest number of instructions for the entire thing as Barcode is "
            f"{very_long.get_min_instr_length_for_long_code()}."
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
