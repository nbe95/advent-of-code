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


def test_get_shortest_instruction() -> None:
    assert Barcode("rgbrgbrgbr").get_len_of_shortest_instr() == 3
    assert Barcode("?rv").get_len_of_shortest_instr() == 2
    assert Barcode("o??v???y").get_len_of_shortest_instr() == 5
    assert Barcode("??bg?v??").get_len_of_shortest_instr() == 4
    assert Barcode("??b?????").get_len_of_shortest_instr() == 1

    with pytest.raises(ValueError):
        assert Barcode("xxx").get_len_of_shortest_instr()
