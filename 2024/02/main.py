"""Advent of Code - 2024-12-02"""

import sys

from report import Report


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        reports: list[Report] = [Report.from_str(line) for line in handle.readlines()]
        print(f"Read {len(reports)} reports.")

        safe: int = sum(1 for r in reports if r.is_safe)
        print(f"{safe} of them are safe.")

        with_exception: int = sum(1 for r in reports if r.is_safe_with_exception)
        print(f"{with_exception} of them are safe allowing one exception.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
