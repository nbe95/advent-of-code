from copy import deepcopy


class LightGrid:
    def __init__(self, grid: list[list[int]]) -> None:
        self._grid: list[list[int]] = [row[:] for row in grid]
        self._anchor: tuple[int, tuple[int, int]] | None = None

    @property
    def width(self) -> int:
        return len(self._grid[0])

    @property
    def height(self) -> int:
        return len(self._grid)

    def _find_cell(self, cell: int) -> tuple[int, int]:
        return next(
            (x, y)
            for y, row in enumerate(self._grid)
            for x, value in enumerate(row)
            if value == cell
        )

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

    def _rotate(self) -> None:
        self._grid = [list(row) for row in zip(*self._grid[::-1])]

    def _flip(self) -> None:
        self._grid = [row[::-1] for row in self._grid]

    def _get_variations(self) -> list["LightGrid"]:
        variations: list[LightGrid] = []
        g = deepcopy(self)
        for _ in range(2):
            for _ in range(4):
                variations.append(deepcopy(g))
                g._rotate()
            g._flip()
        return variations

    def locate(self, target: int, fixed: dict[int, tuple[int, int]]) -> tuple[int, int] | None:
        anchor_cell, anchor_xy = next(iter(fixed.items()))
        self.set_coordinates(anchor_cell, anchor_xy)

        for variant in self._get_variations():
            if all(variant.get_coordinates(cell) == xy for cell, xy in fixed.items()):
                return variant.get_coordinates(target)
        return None
