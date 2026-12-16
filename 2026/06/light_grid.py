from typing import Iterator

from common.grid import Grid


class LightGrid(Grid[int]):
    def __init__(self, grid: list[list[int]]) -> None:
        super().__init__(grid)
        self._anchor: tuple[int, tuple[int, int]] | None = None

    def set_coordinates(self, cell: int, coordinates: tuple[int, int]) -> None:
        self._anchor = (cell, coordinates)

    def get_coordinates(self, cell: int) -> tuple[int, int] | None:
        if self._anchor is None:
            return None
        anchor_cell, anchor_coords = self._anchor
        a = self.find(anchor_cell)
        c = self.find(cell)
        assert a is not None and c is not None
        return (anchor_coords[0] + c[0] - a[0], anchor_coords[1] + c[1] - a[1])

    def _get_variations(self) -> Iterator["LightGrid"]:
        g: LightGrid = self
        for _ in range(2):
            for _ in range(4):
                yield g
                g = g.rotate_cw()
            g = g.flip_horizontal()

    def locate(self, target: int, fixed: dict[int, tuple[int, int]]) -> tuple[int, int] | None:
        anchor_cell, anchor_xy = next(iter(fixed.items()))

        for variant in self._get_variations():
            variant.set_coordinates(anchor_cell, anchor_xy)
            if all(variant.get_coordinates(cell) == xy for cell, xy in fixed.items()):
                return variant.get_coordinates(target)
        return None
