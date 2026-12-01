from count import count_most_often


def test_list() -> None:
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
    assert count_most_often(numbers, 3) == [57, 43, 76]
