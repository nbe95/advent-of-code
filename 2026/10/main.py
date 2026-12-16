"""Advent of Code - 2026-12-10"""

import sys

from mazes import Maze, MazesRegion, solve_with_astar


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        regions: list[MazesRegion] = MazesRegion.parse_input(handle.read())
        print(f"Read {len(regions)} maze regions.")

        product: int = 1
        for number, region in enumerate(regions):
            mazes: list[Maze] = region.get_mazes()
            print(f"Region #{number+1} contains {len(mazes)} mazes.")
            total_instr: int = 0
            for number, maze in enumerate(mazes):
                instr: int = len(solve_with_astar([maze]))
                print(f"\tMaze #{number+1} needs {instr} instructions to be solved.")
                total_instr += instr
            product *= total_instr

        print(f"Product over all instructions is {product}.")
        print()

        product = 1
        for number, region in enumerate(regions):
            mazes = region.get_mazes()
            instr = len(solve_with_astar(mazes))
            print(
                f"Region #{number+1} with {len(mazes)} mazes "
                f"needs {instr} instructions to be solved at once."
            )
            product *= instr

        print(f"Product over all instructions solved at once is {product}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
