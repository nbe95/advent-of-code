import pytest
from xmas import find_plain, find_xmas

from common.grid import Grid


@pytest.fixture
def grid() -> Grid[str]:
    return Grid.from_str("""\
MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX""")


def test_find_plain(grid: Grid) -> None:
    assert find_plain(grid) == 18


def test_find_xmas(grid: Grid) -> None:
    assert find_xmas(grid) == 9
