from common.constants import DIRECTIONS
from common.coordinates import add_xy
from common.grid import Grid


def count_guard_positions(grid: Grid[str]) -> int:
    initial_field: str = "^"
    direction: str = "t"

    turns: dict[str, str] = {"t": "r", "r": "b", "b": "l", "l": "t"}

    visited: set[tuple[int, int, str]] = set()

    pos: tuple[int, int] | None = grid.find(initial_field)
    assert pos is not None

    while grid.in_bounds(*pos):
        next_pos: tuple[int, int] = add_xy(pos, DIRECTIONS[direction])

        # Keep track of already visited cells with respect to our direction
        # Detected endless loop? -> return -1
        if (*next_pos, direction) in visited:
            return -1

        # Turn if next position is an obstacle
        if grid.get(*next_pos) == "#":
            direction = turns[direction]
        else:
            pos = next_pos
            visited.add((*pos, direction))

    return len(set((x, y) for x, y, _ in visited)) - 1


def count_possible_obstacles(grid: Grid[str]) -> int:
    total: int = 0
    for x, y in grid.find_iter("."):
        grid_with_obstacle: Grid[str] = grid.copy()
        grid_with_obstacle.set(x, y, "#")
        if count_guard_positions(grid_with_obstacle) < 0:
            total += 1
    return total
