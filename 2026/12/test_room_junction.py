from conftest import load_grid, load_room
from room import Room
from room_junction import (
    RoomJunction,
    junction_grid_to_str,
    simplify,
    simplify_mundane,
    simplify_recursive,
)


def test_junction_grid(all_rooms: dict[str, Room]) -> None:
    junctions: dict[str, RoomJunction] = {
        name: simplify_mundane(room.mundane) for name, room in all_rooms.items()
    }

    assert junction_grid_to_str(all_rooms["y"].recursive, junctions) == """\
.┌─┘.
─.┼.─
─────
─.┼.─
.┌─┘."""


def test_simplify_1st_level() -> None:
    assert not simplify_mundane(load_grid("grid-connects-nothing"))
    assert simplify_mundane(load_grid("grid-connects-tb")) == {frozenset("tb"): 6}
    assert simplify_mundane(load_grid("grid-connects-tl")) == {frozenset("tl"): 30}
    assert simplify_mundane(load_grid("grid-connects-tr-and-bl")) == {
        frozenset("tr"): 4,
        frozenset("bl"): 4,
    }
    assert simplify_mundane(load_grid("grid-connects-all")) == {
        frozenset("tr"): 4,
        frozenset("tl"): 4,
        frozenset("br"): 4,
        frozenset("bl"): 4,
        frozenset("tb"): 4,
        frozenset("lr"): 4,
    }
    assert simplify_mundane(load_grid("T-expansion-mundane")) == {frozenset("lr"): 40}
    assert simplify_mundane(load_room("y").mundane) == {frozenset("lr"): 6}


def test_simplify_2nd_level(all_rooms: dict[str, Room]) -> None:
    junctions: dict[str, RoomJunction] = {
        name: simplify_mundane(all_rooms[name].mundane)
        for _, _, name in all_rooms["y"].recursive.cells()
    }
    assert simplify_recursive(all_rooms["y"].recursive, junctions) == {frozenset("lr"): 34}


def test_simplify_all_levels(all_rooms: dict[str, Room]) -> None:
    assert simplify(all_rooms, "T", 8) == 19472200
