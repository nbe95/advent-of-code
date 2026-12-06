import pytest
from count import count_least_common, count_most_common

# fmt: off
NUMBERS: list[int] = [
    57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76
]
# fmt: on


@pytest.mark.parametrize(
    ("n", "expected"),
    [(1, [57]), (2, [57, 43]), (3, [57, 43, 76])],
)
def test_most_common(n: int, expected: list[int]) -> None:
    assert count_most_common(NUMBERS, n) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [(1, [55]), (2, [55, 45]), (3, [55, 45, 78])],
)
def test_least_common(n: int, expected: list[int]) -> None:
    assert count_least_common(NUMBERS, n) == expected
