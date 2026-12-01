from count import count_least_common, count_most_common

numbers: list[int] = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def test_most_common() -> None:
    assert count_most_common(numbers, 1) == [57]
    assert count_most_common(numbers, 2) == [57, 43]
    assert count_most_common(numbers, 3) == [57, 43, 76]


def test_least_common() -> None:
    assert count_least_common(numbers, 1) == [55]
    assert count_least_common(numbers, 2) == [55, 45]
    assert count_least_common(numbers, 3) == [55, 45, 78]
