def add_xy(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    assert len(a) == 2 and len(b) == 2
    return _add_tuples(a, b)  # type: ignore[return-value]


def add_xyz(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    assert len(a) == 3 and len(b) == 3
    return _add_tuples(a, b)  # type: ignore[return-value]


def _add_tuples(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(t) for t in zip(a, b, strict=True))


def sub_xy(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    assert len(a) == 2 and len(b) == 2
    return _sub_tuples(a, b)  # type: ignore[return-value]


def sub_xyz(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    assert len(a) == 3 and len(b) == 3
    return _sub_tuples(a, b)  # type: ignore[return-value]


def _sub_tuples(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(t[0] - t[1] for t in zip(a, b, strict=True))
