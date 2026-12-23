import pytest
from lists import calc_distance_apart, calc_similarity_score, parse_input

INPUT: str = """\
3   4
4   3
2   5
1   3
3   9
3   3"""


@pytest.fixture
def lists() -> tuple[list[int], list[int]]:
    return [3, 4, 2, 1, 3, 3], [4, 3, 5, 3, 9, 3]


def test_parse_input(lists: tuple[list[int], list[int]]) -> None:
    assert parse_input(INPUT) == lists


def test_calc_distance_apart(lists: tuple[list[int], list[int]]) -> None:
    assert calc_distance_apart(*lists) == 11


def test_similarity_score(lists: tuple[list[int], list[int]]) -> None:
    assert calc_similarity_score(*lists) == 31
