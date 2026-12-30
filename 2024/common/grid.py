from collections.abc import Callable
from typing import Any, ClassVar, Generic, Iterator, Self, TypeVar

T = TypeVar("T")


class Grid(Generic[T]):
    """Generic class to support different kinds of cell grids consisting of one char/number each.

    Usage:
        str_grid: Grid[str] = Grid("abc\ndef")
        int_grid: Grid[int] = Grid("123\n456", int)

    When inheriting from Grid[T], set _parse to the corresponding type.
    """

    _parse: ClassVar[Callable[[str], Any]] = str

    def __init__(self, rows: list[list[T]]) -> None:
        self._grid: list[list[T]] = rows

    @classmethod
    def from_str(cls, text: str, parse: Callable[[str], T] | None = None) -> Self:
        p = parse or cls._parse
        return cls([[p(char) for char in line] for line in text.splitlines()])

    def __str__(self) -> str:
        return "\n".join("".join(str(value) for value in row) for row in self._grid)

    def copy(self) -> Self:
        return type(self)([row[:] for row in self._grid])

    @property
    def width(self) -> int:
        return len(self._grid[0])

    @property
    def height(self) -> int:
        return len(self._grid)

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Grid):
            return NotImplemented
        return self._grid == other._grid

    def get(self, x: int, y: int, fallback: T | None = None) -> T | None:
        if not self.in_bounds(x, y):
            return fallback
        return self._grid[y][x]

    def __getitem__(self, xy: tuple[int, int]) -> T:
        x, y = xy
        return self._grid[y][x]

    def set(self, x: int, y: int, value: T) -> None:
        self._grid[y][x] = value

    def __contains__(self, target: object) -> bool:
        return any(value == target for _, _, value in self.cells())

    def cells(self) -> Iterator[tuple[int, int, T]]:
        for y, row in enumerate(self._grid):
            for x, value in enumerate(row):
                yield x, y, value

    def __iter__(self) -> Iterator[tuple[int, int, T]]:
        return self.cells()

    def count(self, target: T) -> int:
        return sum(1 for _, _, value in self.cells() if value == target)

    def find(self, target: T) -> tuple[int, int] | None:
        return next(self.find_iter(target), None)

    def find_iter(self, target: T) -> Iterator[tuple[int, int]]:
        return iter((x, y) for x, y, value in self.cells() if value == target)

    def find_all(self, target: T) -> list[tuple[int, int]]:
        return list(self.find_iter(target))

    def flip_horizontal(self) -> Self:
        return type(self)([row[::-1] for row in self._grid])

    def flip_vertical(self) -> Self:
        return type(self)([row[:] for row in reversed(self._grid)])

    def rotate_cw(self) -> Self:
        return type(self)([list(col) for col in zip(*self._grid[::-1])])
