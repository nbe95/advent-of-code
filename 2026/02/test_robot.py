from copy import copy

from robot import Robot

robot = Robot("roygbv")


def test_move() -> None:
    r = copy(robot)
    assert r.move_to("o") == 1
    assert r.move_to("b") == 3
    assert r.move_to("b") == 6
    assert r.move_to("v") == 1
    assert r.move_to("b") == 5


def test_travel() -> None:
    assert copy(robot).travel("roygbv") == 11
    assert copy(robot).travel("vbgyor") == 30
    assert copy(robot).travel("vvvvvv") == 35


def test_longest_path() -> None:
    assert copy(robot).travel_with_longest_path("vrvbvg") == (33, "rvvvbg")
    assert copy(robot).travel_with_longest_path("groovyyoyo")[0] == 55
    assert copy(robot).travel_with_longest_path("roygbvroygbvroygbv")[0] == 103
