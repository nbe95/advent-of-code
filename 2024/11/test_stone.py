import pytest
from stone import blink, blink_brute_force, blink_with_cache, parse_input


def test_parse_input() -> None:
    assert parse_input("0 1 10 99 999") == [0, 1, 10, 99, 999]


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (0, [1]),
        (1, [2024]),
        (10, [1, 0]),
        (99, [9, 9]),
        (999, [2021976]),
    ],
)
def test_blink_once(number, expected: list[int]) -> None:
    assert blink(number) == expected


@pytest.mark.parametrize(
    ("numbers", "times", "expected"),
    [
        ([0, 1, 10, 99, 999], 1, [1, 2024, 1, 0, 9, 9, 2021976]),
        # fmt: off
        ([125, 17], 6, [
            2097446912, 14168, 4048, 2, 0, 2, 4, 40, 48,
            2024, 40, 48, 80, 96, 2, 8, 6, 7, 6, 0, 3, 2
        ]),
        # fmt: on
    ],
)
def test_blink_brute_force(numbers: list[int], times: int, expected: list[int]) -> None:
    assert blink_brute_force(numbers, times) == expected


@pytest.mark.parametrize(
    ("numbers", "times", "expected"),
    [
        ([0, 1, 10, 99, 999], 1, [1, 2024, 1, 0, 9, 9, 2021976]),
        # fmt: off
        ([125, 17], 6, [
            2097446912, 14168, 4048, 2, 0, 2, 4, 40, 48,
            2024, 40, 48, 80, 96, 2, 8, 6, 7, 6, 0, 3, 2
        ]),
        # fmt: on
    ],
)
def test_blink_with_caching(numbers: list[int], times: int, expected: list[int]) -> None:
    assert blink_with_cache(numbers, times) == len(expected)
