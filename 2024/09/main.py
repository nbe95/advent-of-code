"""Advent of Code - 2024-12-09"""

from disk_map import calc_checksum, expand_disk_map, move_upfront, move_upfront_whole_files

from common import AocInput


def main() -> None:
    with AocInput() as input:
        disk_map: str = str(input.read()).strip()
        print(f"Read disk map consisting of {len(disk_map)} entries.")

        expanded: list[str] = expand_disk_map(disk_map)
        print(f"Expanded disk map contains {len(expanded)} entries.")

        moved: list[str] = move_upfront(expanded)
        checksum: int = calc_checksum(moved)
        print(f"Checksum of moved disk map is {checksum}.")

        moved = move_upfront_whole_files(expanded)
        checksum = calc_checksum(moved)
        print(f"Checksum of moved disk map with whole files only is {checksum}.")


if __name__ == "__main__":
    main()
