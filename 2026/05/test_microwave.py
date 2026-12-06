import pytest
from microwave import FancyMicrowave, get_all_possible_numbers, get_possible_numbers

BUTTONS: set[str] = {"9", "*9", "/2", "1->9", "oct", "bksp"}


@pytest.mark.parametrize(
    ("start", "button", "times", "expected"),
    [
        (0, "3", 1, 3),
        (0, "3", 2, 33),
        (0, "*11", 1, 0),
        (123, "*11", 1, 1353),
        (118, "/7", 1, 16),
        (118, "/7", 2, 2),
        (101, "1->8", 1, 808),
        (0, "0->8", 1, 8),
        (123, "oct", 1, 173),
        (123, "oct", 2, 255),
        (26, "bksp", 1, 2),
        (26, "bksp", 2, 0),
        (26, "bksp", 3, 0),
    ],
)
def test_press(start: int, button: str, times: int, expected: int) -> None:
    assert FancyMicrowave(start).press(button, times).value == expected


def test_max_value() -> None:
    assert FancyMicrowave(4096).press("*2").value == 8192
    assert FancyMicrowave(4096).press("*2", 2).value == 8192


def test_button_parsing() -> None:
    assert FancyMicrowave.parse_buttons("[9] [*9] [/2] [1->9] [oct] [bksp]") == BUTTONS


def test_possible_numbers() -> None:
    # fmt: off
    expected = {
        0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99, 119, 121, 143, 729, 819, 891, 999
    }
    # fmt: on
    assert get_possible_numbers(BUTTONS, 3) == expected


def test_all_possible_numbers() -> None:
    assert sum(get_all_possible_numbers(BUTTONS)) == 35332647
