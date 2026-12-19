from pathlib import Path

import pytest
from rooms import (
    Room,
    RoomJunction,
    expand,
    parse_input,
    simplify,
    simplify_mundane,
    simplify_recursive,
)

from common.grid import Grid

ROOMS_DIR = Path(__file__).parent / "test_rooms"


def load_room(name: str) -> Room:
    return Room.from_lines((ROOMS_DIR / f"{name}.txt").read_text().splitlines())[1]


def load_grid(name: str) -> Grid[str]:
    return Grid.from_str((ROOMS_DIR / f"{name}.txt").read_text())


@pytest.fixture
def all_rooms() -> dict[str, Room]:
    return parse_input((ROOMS_DIR / "all.txt").read_text())


def test_parse_single_room() -> None:
    room: Room = load_room("T")
    assert room.recursive == Grid.from_str("""\
92uu9
2929u
TTu2T
uuu29
99u9u""")

    assert room.mundane == Grid.from_str("""\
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
        "x": load_room("x"),
        "y": load_room("y"),
    }


def test_mundane_expansion(all_rooms: dict[str, Room]) -> None:
    grid: Grid[str] = expand(all_rooms, "T", False)

    assert grid.width == 25
    assert grid.height == 25
    assert grid == load_grid("T-expansion-mundane")


def test_recursive_expansion(all_rooms: dict[str, Room]) -> None:
    grid: Grid[str] = expand(all_rooms, "T", True)

    assert grid.width == 25
    assert grid.height == 25
    assert grid == load_grid("T-expansion-recursive")


def test_simplify_1st_level() -> None:
    grid_nothing: Grid[str] = load_grid("grid-connects-nothing")
    assert simplify_mundane(grid_nothing) == None

    grid_bt: Grid[str] = load_grid("grid-connects-bt")
    assert simplify_mundane(grid_bt) == RoomJunction(set("bt"), 6)

    grid_tl: Grid[str] = load_grid("grid-connects-tl")
    assert simplify_mundane(grid_tl) == RoomJunction(set("tl"), 30)

    room_T: Grid[str] = load_grid("T-expansion-mundane")
    assert simplify_mundane(room_T) == RoomJunction(set("lr"), 40)

    room_y: Room = load_room("y")
    assert simplify_mundane(room_y.mundane) == RoomJunction(set("lr"), 6)


def test_simplify_2nd_level(all_rooms: dict[str, Room]) -> None:
    junctions: dict[str, RoomJunction | None] = {
        name: simplify_mundane(all_rooms[name].mundane)
        for _, _, name in all_rooms["y"].recursive.cells()
    }
    assert simplify_recursive(all_rooms, "y", junctions) == RoomJunction(set("lr"), 34)


def test_simplify_all_levels(all_rooms: dict[str, Room]) -> None:
    assert simplify(all_rooms, "T") == 19472200
