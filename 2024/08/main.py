"""Advent of Code - 2024-12-08"""

from antennas import AntennaGrid

from common import AocInput


def main() -> None:
    with AocInput() as input:
        grid: AntennaGrid = AntennaGrid.from_str(input.read())
        antennas: int = sum(len(v) for v in grid.antennas.values())
        print(f"Read {grid.width}x{grid.height} grid with {antennas} antennas.")

        antinodes: int = len(grid.get_antinodes())
        print(f"Grid contains {antinodes} antinodes (single mode).")

        antinodes = len(grid.get_antinodes(True))
        print(f"Grid contains {antinodes} antinodes (multi mode).")


if __name__ == "__main__":
    main()
