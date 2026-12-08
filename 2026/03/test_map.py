from pathlib import Path

import pytest
from treemap import TreeMap

MAPS_DIR = Path(__file__).parent / "test_maps"


def load_map(name: str) -> TreeMap:
    return TreeMap.from_lines((MAPS_DIR / f"{name}.txt").read_text().splitlines())


@pytest.mark.parametrize(
    ("name", "width", "height", "trees"),
    [
        ("1a", 5, 5, 4),
        ("1b", 5, 5, 4),
        ("1c", 5, 5, 4),
        ("1d", 5, 5, 16),
        ("2a", 4, 4, 8),
        ("2b", 5, 5, 7),
        ("2c", 7, 7, 8),
        ("2d", 5, 5, 10),
        ("3a", 5, 5, 9),
        ("3b", 5, 5, 25),
    ],
)
def test_parse_map(name: str, width: int, height: int, trees: int) -> None:
    tree_map = load_map(name)
    assert (tree_map.width, tree_map.height, len(tree_map.trees)) == (width, height, trees)


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("1a", 1),
        ("1b", 1),
        ("1c", 1),
        ("1d", 1),
        ("2a", 2),
        ("2b", 2),
        ("2c", 2),
        ("2d", 2),
        ("3a", 5),
        ("3b", 30),
    ],
)
def test_count_squares(name: str, expected: int) -> None:
    assert load_map(name).count_squares() == expected


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("4a", 1),
        ("4b", 1),
        ("4c", 1),
        ("4d", 1),
        ("5a", 6),
        ("5b", 6),
        ("6a", 5),
        ("6b", 196),
    ],
)
def test_count_rotated_squares(name: str, expected: int) -> None:
    assert load_map(name).count_rotated_squares() == expected
