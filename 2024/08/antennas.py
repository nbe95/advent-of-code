from common.coordinates import add_xy, sub_xy
from common.grid import Grid


class AntennaGrid(Grid[str]):

    @property
    def antennas(self) -> dict[str, set[tuple[int, int]]]:
        towers: set[str] = {id for _, _, id in self.cells() if id != "."}
        return {id: set(self.find_all(id)) for id in towers}

    def get_antinodes(self, multiple: bool = False) -> set[tuple[int, int]]:
        result: set[tuple[int, int]] = set()

        # Combine each antenna with each one with the same ID
        for _, positions in self.antennas.items():
            for pos in positions:
                for other in set(positions) - {pos}:
                    if multiple:
                        result.update(self._calc_multiple_antinodes(pos, other))
                    else:
                        result.add(self._calc_single_antinode(pos, other))

        # Ignore anything out of bounds
        return {xy for xy in result if self.in_bounds(*xy)}

    @staticmethod
    def _calc_single_antinode(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        # Extend x/y difference once
        return add_xy(a, sub_xy(a, b))

    def _calc_multiple_antinodes(
        self, a: tuple[int, int], b: tuple[int, int]
    ) -> set[tuple[int, int]]:
        result: list[tuple[int, int]] = [a]
        deltas: tuple[int, int] = sub_xy(a, b)

        # Keep adding x/y differences until we're out of bounds
        while self.in_bounds(*result[-1]):
            result.append(add_xy(result[-1], deltas))

        return set(result)
