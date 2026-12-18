from pathlib import Path

import pytest
from rooms import Room, calc_fewest_steps_mundane, expand_mundanely, expand_recursively, parse_input

from common.grid import Grid

ROOMS_DIR = Path(__file__).parent / "test_rooms"


def load_room(name: str) -> Room:
    return Room.from_lines((ROOMS_DIR / f"{name}.txt").read_text().splitlines())[1]


def load_grid(name: str) -> Grid[str]:
    return Grid.from_str((ROOMS_DIR / f"{name}.txt").read_text())


@pytest.fixture
def all_rooms() -> dict[str, Room]:
    return parse_input((ROOMS_DIR / "all.txt").read_text())


@pytest.fixture
def room_t() -> Room:
    return load_room("T")


def test_parse_single_room(room_t: Room) -> None:
    assert room_t.recursive == Grid.from_str("""\
92uu9
2929u
TTu2T
uuu29
99u9u""")

    assert room_t.mundane == Grid.from_str("""\
##.##
##..#
..#..
#...#
##.##""")


def test_parse_entire_input(all_rooms: dict[str, Room]) -> None:
    assert all_rooms == {
        "T": load_room("T"),
        "u": load_room("u"),
        "9": load_room("9"),
        "2": load_room("2"),
    }


def test_mundane_expansion(all_rooms: dict[str, Room]) -> None:
    grid: Grid[str] = expand_mundanely(all_rooms, "T")

    assert grid.width == 25
    assert grid.height == 25
    assert grid == load_grid("T-expansion-mundane")


def test_recursive_expansion(all_rooms: dict[str, Room]) -> None:
    grid: Grid[str] = expand_recursively(all_rooms, "T")

    assert grid.width == 25
    assert grid.height == 25
    assert grid == load_grid("T-expansion-recursive")


def test_calc_fewest_steps(all_rooms: dict[str, Room]) -> None:
    grid: Grid[str] = expand_mundanely(all_rooms, "T")
    assert calc_fewest_steps_mundane(grid) == 19472200
