"""Advent of Code - 2024-12-02"""

from report import Report

from common.aoc import AocInput


def main() -> None:
    with AocInput() as input:
        reports: list[Report] = [Report.from_str(line) for line in input.readlines()]
        print(f"Read {len(reports)} reports.")

        safe: int = sum(1 for r in reports if r.is_safe)
        print(f"{safe} of them are safe.")

        with_exception: int = sum(1 for r in reports if r.is_safe_with_exception)
        print(f"{with_exception} of them are safe allowing one exception.")


if __name__ == "__main__":
    main()
