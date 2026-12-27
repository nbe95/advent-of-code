"""Advent of Code - 2024-12-07"""

from equation import Equation

from common import AocInput


def main() -> None:
    with AocInput() as input:
        equations: list[Equation] = [Equation.from_str(line) for line in input.readlines()]
        print(f"Read {len(equations)} equations.")

        result: int = sum(e.result for e in equations if e.is_solvable())
        print(f"Calibration result for all solvable equations is {result}.")

        result = sum(e.result for e in equations if e.is_solvable(True))
        print(f"Calibration result for all solvable equations with concat operator is {result}.")


if __name__ == "__main__":
    main()
