import pytest
from robot import Robot


@pytest.fixture
def bot():
    return Robot("roygbv")


def test_move(bot: Robot) -> None:
    assert bot.move_to("o") == 1
    assert bot.move_to("b") == 3
    assert bot.move_to("b") == 6
    assert bot.move_to("v") == 1
    assert bot.move_to("b") == 5


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_travel(bot: Robot, path: str, expected: int) -> None:
    assert bot.travel(path) == expected


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_longest_path(bot: Robot, path: str, expected: int) -> None:
    assert bot.travel_with_longest_path(path)[0] == expected
