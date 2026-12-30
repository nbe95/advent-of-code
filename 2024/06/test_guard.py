import pytest
from guard import count_guard_positions, count_possible_obstacles

from common.grid import Grid


@pytest.fixture
def grid() -> Grid[str]:
    return Grid.from_str("""\
....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...""")


def test_count_guard_positions(grid: Grid[str]) -> None:
    assert count_guard_positions(grid) == 41


def test_count_possible_obstacles(grid: Grid[str]) -> None:
    assert count_possible_obstacles(grid) == 6
