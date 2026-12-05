from microwave import FancyMicrowave

buttons: set[str] = {"9", "*9", "/2", "1->9", "oct", "bksp"}


def test_button_input() -> None:
    assert FancyMicrowave(0).press("3").value == 3
    assert FancyMicrowave(0).press("3", 2).value == 33

    assert FancyMicrowave(0).press("*11").value == 0
    assert FancyMicrowave(123).press("*11").value == 1353

    assert FancyMicrowave(118).press("/7").value == 16
    assert FancyMicrowave(118).press("/7", 2).value == 2

    assert FancyMicrowave(101).press("1->8").value == 808
    assert FancyMicrowave(0).press("0->8").value == 8

    assert FancyMicrowave(123).press("oct").value == 173
    assert FancyMicrowave(123).press("oct", 2).value == 255

    assert FancyMicrowave(26).press("bksp").value == 2
    assert FancyMicrowave(26).press("bksp", 2).value == 0
    assert FancyMicrowave(26).press("bksp", 3).value == 0


def test_max_value() -> None:
    assert FancyMicrowave(4096).press("*2").value == 8192
    assert FancyMicrowave(4096).press("*2", 2).value == 8192


def test_button_parsing() -> None:
    assert FancyMicrowave.parse_buttons("[9] [*9] [/2] [1->9] [oct] [bksp]") == {
        "9",
        "*9",
        "/2",
        "1->9",
        "oct",
        "bksp",
    }


def test_possible_numbers() -> None:
    assert FancyMicrowave.get_possible_numbers(buttons, 3) == {
        0,
        1,
        2,
        4,
        5,
        8,
        9,
        11,
        13,
        36,
        40,
        49,
        81,
        89,
        99,
        119,
        121,
        143,
        729,
        819,
        891,
        999,
    }


def test_all_possible_numbers() -> None:
    assert sum(FancyMicrowave.get_all_possible_numbers(buttons)) == 35332647
