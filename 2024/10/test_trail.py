import pytest
from trail import HikingTrail


@pytest.fixture
def trail() -> HikingTrail:
    return HikingTrail.from_str("""\
89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732""")


def test_get_heads(trail: HikingTrail) -> None:
    assert trail.heads == {(2, 0), (4, 0), (4, 2), (6, 4), (2, 5), (5, 5), (0, 6), (6, 6), (1, 7)}


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ((2, 0), 5),
        ((4, 0), 6),
        ((4, 2), 5),
        ((6, 4), 3),
        ((2, 5), 1),
        ((5, 5), 3),
        ((6, 6), 3),
        ((1, 7), 5),
    ],
)
def test_get_head_score(trail: HikingTrail, head: tuple[int, int], expected: int) -> None:
    assert trail.get_head_score(*head) == expected


def test_get_total_score(trail: HikingTrail) -> None:
    assert trail.get_total_score() == 36


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ((2, 0), 20),
        ((4, 0), 24),
        ((4, 2), 10),
        ((6, 4), 4),
        ((2, 5), 1),
        ((5, 5), 4),
        ((6, 6), 8),
        ((1, 7), 5),
    ],
)
def test_get_head_rating(trail: HikingTrail, head: tuple[int, int], expected: int) -> None:
    assert trail.get_head_rating(*head) == expected


def test_get_total_rating(trail: HikingTrail) -> None:
    assert trail.get_total_rating() == 81
