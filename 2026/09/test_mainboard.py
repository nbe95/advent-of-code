import pytest
from mainboard import Mainboard


@pytest.fixture
def mb() -> Mainboard:
    return Mainboard.from_str("""\
...#..
......
F...F.
L..7..
......
...#..""")


@pytest.fixture
def mb_big() -> Mainboard:
    return Mainboard.from_str("""\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""")


def test_parsing_and_attributes(mb: Mainboard) -> None:
    assert str(mb) == """\
...#..
......
F...F.
L..7..
......
...#.."""

    assert mb.width == 6
    assert mb.height == 6

    assert mb[0, 0] == "."
    assert mb[5, 5] == "."
    assert mb[4, 2] == "F"
    assert mb[3, 3] == "7"


def test_solve_by_deduction(mb: Mainboard, mb_big: Mainboard) -> None:
    mb.solve_by_deduction()
    assert str(mb) == """\
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""

    mb_big.solve_by_deduction()
    assert str(mb_big) == """\
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""


def test_solve_all(mb: Mainboard, mb_big: Mainboard) -> None:
    mb.solve_all()
    assert str(mb) == """\
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ"""

    mb_big.solve_all()
    assert str(mb_big) == """\
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J"""


def test_calc_print_time() -> None:
    mb: Mainboard = Mainboard.from_str("""\
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""")

    small: Mainboard = Mainboard.from_str("""\
F-7
|#|
L-J""")

    big: Mainboard = Mainboard.from_str("""\
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J""")

    assert mb.calc_print_time() == 290521
    assert small.calc_print_time() == 50104
    assert big.calc_print_time() == 1853455
