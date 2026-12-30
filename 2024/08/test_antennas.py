import pytest
from antennas import AntennaGrid


@pytest.fixture
def grid() -> AntennaGrid:
    return AntennaGrid.from_str("""\
............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............""")


def test_get_antennas(grid: AntennaGrid) -> None:
    assert grid.antennas == {
        "0": {(4, 4), (5, 2), (7, 3), (8, 1)},
        "A": {(6, 5), (8, 8), (9, 9)},
    }


def test_get_single_antinodes(grid: AntennaGrid) -> None:
    assert grid.get_antinodes() == {
        (6, 0),
        (11, 0),
        (3, 1),
        (4, 2),
        (10, 2),
        (2, 3),
        (9, 4),
        (1, 5),
        (6, 5),
        (3, 6),
        (0, 7),
        (7, 7),
        (10, 10),
        (10, 11),
    }


def test_get_multiple_antinodes(grid: AntennaGrid) -> None:
    assert grid.get_antinodes(True) == {
        (0, 0),
        (1, 0),
        (6, 0),
        (11, 0),
        (1, 1),
        (3, 1),
        (8, 1),
        (2, 2),
        (4, 2),
        (5, 2),
        (10, 2),
        (2, 3),
        (3, 3),
        (7, 3),
        (4, 4),
        (9, 4),
        (1, 5),
        (5, 5),
        (6, 5),
        (11, 5),
        (3, 6),
        (6, 6),
        (0, 7),
        (5, 7),
        (7, 7),
        (2, 8),
        (8, 8),
        (4, 9),
        (9, 9),
        (1, 10),
        (10, 10),
        (3, 11),
        (10, 11),
        (11, 11),
    }

    assert len(grid.get_antinodes(True)) == 34
