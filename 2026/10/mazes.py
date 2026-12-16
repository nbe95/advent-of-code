import heapq
from collections import deque

from common.grid import Grid

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
INFINITY = float("inf")


class Maze(Grid[str]):
    @staticmethod
    def manhattan_dist(a: tuple[int, int], b: tuple[int, int]) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def bfs_distances(self, goal: tuple[int, int] | None) -> dict[tuple[int, int], int]:
        assert goal is not None
        dist: dict[tuple[int, int], int] = {goal: 0}
        queue: deque[tuple[int, int]] = deque([goal])
        while queue:
            x, y = queue.popleft()
            for delta_x, delta_y in DIRECTIONS.values():
                nx, ny = x + delta_x, y + delta_y
                if self.in_bounds(nx, ny) and self[nx, ny] != "#" and (nx, ny) not in dist:
                    dist[(nx, ny)] = dist[(x, y)] + 1
                    queue.append((nx, ny))
        return dist


class MazesRegion(Grid[str]):
    def get_mazes(self) -> list[Maze]:
        str_grid: list[str] = str(self).splitlines()

        # Find border lines bisecting different sub-regions
        regions: list[Maze] = []
        last_x: int = 0
        for x in range(1, self.width):
            if all(self[x, y] == "#" for y in range(self.height)):
                regions.append(Maze([list(line[last_x : x + 1]) for line in str_grid]))
                last_x = x
        return regions

    @classmethod
    def parse_input(cls, text: str) -> list["MazesRegion"]:
        return [MazesRegion.from_str(region) for region in text.split("\n\n")]


def solve_with_astar(mazes: list[Maze]) -> list[tuple[int, int]]:
    starts = tuple(m.find("@") or (0, 0) for m in mazes)
    goals = tuple(m.find("S") or (0, 0) for m in mazes)
    dists = [maze.bfs_distances(goal) for maze, goal in zip(mazes, goals)]

    def heuristics(state: tuple[tuple[int, int], ...]) -> float:
        return max(d.get(s, INFINITY) for d, s in zip(dists, state))

    h_start = heuristics(starts)
    if h_start == INFINITY:
        return []

    open_heap: list[tuple[float, int, tuple[tuple[int, int], ...]]] = [(h_start, 0, starts)]
    came_from: dict = {}
    g_score: dict = {starts: 0}

    while open_heap:
        _, g, state = heapq.heappop(open_heap)

        if state == goals:
            moves: list[tuple[int, int]] = []
            while state in came_from:
                state, move = came_from[state]
                moves.append(move)
            return moves[::-1]

        if g > g_score[state]:
            continue  # old heap entry

        for delta_x, delta_y in DIRECTIONS.values():
            next_list: list[tuple[int, int]] = []
            for maze, (x, y) in zip(mazes, state):
                nx, ny = x + delta_x, y + delta_y
                if maze.in_bounds(nx, ny) and maze[nx, ny] != "#":
                    next_list.append((nx, ny))
                else:
                    next_list.append((x, y))  # Robots must not run into walls!
            next_tuple = tuple(next_list)

            h_next = heuristics(next_tuple)
            if h_next == INFINITY:
                continue  # At least one robot cannot reach its goal

            ng = g + 1
            if ng < g_score.get(next_tuple, INFINITY):
                g_score[next_tuple] = ng
                came_from[next_tuple] = (state, (delta_x, delta_y))
                heapq.heappush(open_heap, (ng + h_next, ng, next_tuple))

    return []  # No common way found
