import pytest
from barcode import Barcode


@pytest.mark.parametrize(
    ("code", "instr", "expected"),
    [
        ("rgbrgbrgbr", "", False),
        ("rgbrgbrgbr", "r", False),
        ("rgbrgbrgbr", "foobar", False),
        ("rgbrgbrgbr", "rgbrgbrgbr", True),
        ("rgbrgbrgbr", "rgb", True),
        ("?rv", "vr", True),
        ("o??v???y", "ovyvo", True),
        ("??bg?v??", "bvbg", True),
        ("??b?????", "b", True),
        ("???", "r", True),
    ],
)
def test_check_instr(code: str, instr: str, expected: bool) -> None:
    assert Barcode(code).check_instr(instr) is expected


@pytest.mark.parametrize(
    ("code", "expected"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
    ],
)
def test_get_min_length(code: str, expected: int) -> None:
    assert Barcode(code).get_min_instr_length() == expected


def test_get_min_length_invalid_code() -> None:
    barcode = Barcode("xxx")
    with pytest.raises(ValueError):
        barcode.get_min_instr_length()


def test_with_damn_long_code() -> None:
    assert (
        Barcode(
            "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
        ).get_min_instr_length_for_long_code()
        == 16
    )
