from collections.abc import Callable
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class Grid(Generic[T]):
    """Generic class to support different kinds of grids.

    Usage:
        str_grid: Grid[str] = Grid("abc\ndef")
        int_grid: Grid[int] = Grid("123\n456", int)
    """

    def __init__(self, rows: list[list[T]]) -> None:
        self._grid = rows

    @classmethod
    def from_str(cls, text: str, parse: Callable[[str], T] = str) -> "Grid[T]":
        return cls([[parse(char) for char in line] for line in text.splitlines()])

    @property
    def width(self) -> int:
        return len(self._grid[0])

    @property
    def height(self) -> int:
        return len(self._grid)

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get(self, x: int, y: int) -> T:
        return self._grid[y][x]

    def set(self, x: int, y: int, value: T) -> None:
        self._grid[y][x] = value

    def find(self, target: T) -> tuple[int, int] | None:
        return next(self.find_all(target), None)

    def find_all(self, target: T) -> Iterator[tuple[int, int]]:
        for y, row in enumerate(self._grid):
            for x, value in enumerate(row):
                if value == target:
                    yield x, y

    def flip_horizontal(self) -> "Grid[T]":
        return type(self)([row[::-1] for row in self._grid])

    def flip_vertical(self) -> "Grid[T]":
        return type(self)([row[:] for row in reversed(self._grid)])

    def rotate_cw(self) -> "Grid[T]":
        return type(self)([list(col) for col in zip(*self._grid[::-1])])

    def __getitem__(self, xy: tuple[int, int]) -> T:
        x, y = xy
        return self.get(x, y)

    def __str__(self) -> str:
        return "\n".join("".join(str(value) for value in row) for row in self._grid)
