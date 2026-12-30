from common.constants import DIRECTIONS
from common.coordinates import add_xy
from common.grid import Grid


class HikingTrail(Grid[int]):
    _parse = int

    @property
    def heads(self) -> set[tuple[int, int]]:
        return set(self.find_all(0))

    def _find_path_bfs(self, x: int, y: int) -> list[tuple[int, int, int]]:
        to_check: list[tuple[int, int, int]] = [(x, y, 0)]
        visited: list[tuple[int, int, int]] = []
        while to_check:
            cell: tuple[int, int, int] = to_check.pop()
            x, y, height = cell
            visited.append((x, y, height))

            for deltas in DIRECTIONS.values():
                neighbor: tuple[int, int] = add_xy((x, y), deltas)

                if self.in_bounds(*neighbor) and self.get(*neighbor) == height + 1:
                    to_check.append((*neighbor, height + 1))
        return visited

    def get_head_score(self, x: int, y: int) -> int:
        return sum(1 for _, _, height in set(self._find_path_bfs(x, y)) if height == 9)

    def get_head_rating(self, x: int, y: int) -> int:
        return sum(1 for _, _, height in self._find_path_bfs(x, y) if height == 9)

    def get_total_score(self) -> int:
        return sum(self.get_head_score(*xy) for xy in self.heads)

    def get_total_rating(self) -> int:
        return sum(self.get_head_rating(*xy) for xy in self.heads)
