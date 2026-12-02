from copy import copy

from pattern import WaypointPattern

pattern = WaypointPattern("roygbv")


def test_move() -> None:
    p = copy(pattern)
    assert p.move_to_next("o") == 1
    assert p.move_to_next("b") == 3
    assert p.move_to_next("b") == 6
    assert p.move_to_next("v") == 1
    assert p.move_to_next("b") == 5


def test_travel() -> None:
    assert copy(pattern).travel("roygbv") == 11
    assert copy(pattern).travel("vbgyor") == 30
    assert copy(pattern).travel("vvvvvv") == 35
