from dataclasses import dataclass

from common.constants import DIAGONALS, DIRECTIONS
from common.coordinates import add_xy
from common.grid import Grid


@dataclass(frozen=True)
class Region:
    name: str
    cells: frozenset[tuple[int, int]]

    @property
    def area(self) -> int:
        return len(self.cells)

    @property
    def perimeter(self) -> int:
        total: int = 0
        for cell in self.cells:
            neighbors: set[tuple[int, int]] = {
                add_xy(cell, deltas) for deltas in DIRECTIONS.values()
            }
            total += sum(1 for n in neighbors if n not in self)
        return total

    @property
    def sides(self) -> int:
        corners: int = 0
        for cell in self.cells:
            for dx, dy in DIAGONALS.values():
                neighbor: bool = add_xy(cell, (dx, dy)) in self.cells
                horizontal: bool = add_xy(cell, (dx, 0)) in self.cells
                vertical: bool = add_xy(cell, (0, dy)) in self.cells

                # Case 1: "Outer corner" (convex)
                if not horizontal and not vertical:
                    corners += 1
                # Case 2: "Inner corner" (concave)
                elif horizontal and vertical and not neighbor:
                    corners += 1
        return corners

    @property
    def price_per_perimeter(self) -> int:
        return self.area * self.perimeter

    @property
    def price_per_side(self) -> int:
        return self.area * self.sides

    @classmethod
    def parse_from_grid(cls, grid: Grid[str], x: int, y: int) -> "Region":
        name: str = grid[(x, y)]
        cells: set[tuple[int, int]] = {(x, y)}

        # Get adjacent cells with bfs
        stack: list[tuple[int, int]] = [(x, y)]
        while stack:
            cell: tuple[int, int] = stack.pop()
            for delta in DIRECTIONS.values():
                neighbor: tuple[int, int] = add_xy(cell, delta)
                if neighbor not in cells and grid.get(*neighbor) == name:
                    stack.append(neighbor)
                    cells.add(neighbor)

        return cls(name, frozenset(cells))

    def __contains__(self, xy: tuple[int, int]):
        return xy in self.cells


class Garden(Grid[str]):

    def parse_regions(self) -> set[Region]:
        regions: set[Region] = set()

        # Iterate over each cell
        for x, y, _ in self.cells():

            # Not parsed yet?
            if not any((x, y) in r for r in regions):
                regions.add(Region.parse_from_grid(self, x, y))

        return regions

    def calc_price_per_perimeter(self) -> int:
        return sum(r.price_per_perimeter for r in self.parse_regions())

    def calc_price_per_side(self) -> int:
        return sum(r.price_per_side for r in self.parse_regions())
