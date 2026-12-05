import pytest
from barcode import Barcode


def test_instruction_matching() -> None:
    assert Barcode("rgbrgbrgbr").check_instr("") == False
    assert Barcode("rgbrgbrgbr").check_instr("r") == False
    assert Barcode("rgbrgbrgbr").check_instr("foobar") == False
    assert Barcode("rgbrgbrgbr").check_instr("rgbrgbrgbr") == True
    assert Barcode("rgbrgbrgbr").check_instr("rgb") == True

    assert Barcode("?rv").check_instr("vr") == True
    assert Barcode("o??v???y").check_instr("ovyvo") == True
    assert Barcode("??bg?v??").check_instr("bvbg") == True
    assert Barcode("??b?????").check_instr("b") == True
    assert Barcode("???").check_instr("r") == True


def test_get_min_length() -> None:
    assert Barcode("rgbrgbrgbr").get_min_instr_length() == 3
    assert Barcode("?rv").get_min_instr_length() == 2
    assert Barcode("o??v???y").get_min_instr_length() == 5
    assert Barcode("??bg?v??").get_min_instr_length() == 4
    assert Barcode("??b?????").get_min_instr_length() == 1

    with pytest.raises(ValueError):
        assert Barcode("xxx").get_min_instr_length()


def test_with_damn_long_code() -> None:
    assert (
        Barcode(
            "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
        ).get_min_instr_length_for_long_code()
        == 16
    )
