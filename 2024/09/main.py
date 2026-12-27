"""Advent of Code - 2024-12-09"""

from disk_map import calc_checksum, expand_disk_map, move_upfront

from common import AocInput


def main() -> None:
    with AocInput() as input:
        disk_map: str = str(input.read()).strip()
        print(f"Read disk map consisting of {len(disk_map)} entries.")

        expanded: list[str] = expand_disk_map(disk_map)
        print(f"Expanded disk map contains {len(expanded)} entries.")

        moved: list[str] = move_upfront(expanded)
        print(f"Moved disk map contains {len(moved)} entries.")

        checksum: int = calc_checksum(moved)
        print(f"Checksum of moved disk map is {checksum}.")


if __name__ == "__main__":
    main()
