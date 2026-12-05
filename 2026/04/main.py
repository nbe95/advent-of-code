"""Advent of Code - 2026-12-04"""

import sys

from barcode import Barcode


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        barcodes: list[Barcode] = [Barcode(line.strip()) for line in handle.readlines()]
        total: int = 0
        for barcode in barcodes:
            instr: int = barcode.get_len_of_shortest_instr()
            print(f"Shortest number of instructions for barcode '{barcode.code}' is {instr}.")
            total += instr
        print(f"Total sum of all instructions is {total}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
