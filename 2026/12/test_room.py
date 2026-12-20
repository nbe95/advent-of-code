from conftest import load_grid, load_room
from room import Room, expand

from common.grid import Grid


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
        "r": load_room("r"),
        "l": load_room("l"),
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
