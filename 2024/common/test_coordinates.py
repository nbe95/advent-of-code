import pytest

from .coordinates import add_xy, add_xyz, sub_xy, sub_xyz


def test_add_xy() -> None:
    assert add_xy((1, 2), (3, -5)) == (4, -3)


def test_add_xy_zero_is_identity() -> None:
    assert add_xy((7, 9), (0, 0)) == (7, 9)


def test_add_xy_is_commutative() -> None:
    assert add_xy((1, 2), (3, 4)) == add_xy((3, 4), (1, 2))


def test_add_xy_negative_values() -> None:
    assert add_xy((-1, -2), (-3, -4)) == (-4, -6)


def test_add_xyz() -> None:
    assert add_xyz((1, 2, 3), (4, -5, 6)) == (5, -3, 9)


def test_add_xyz_zero_is_identity() -> None:
    assert add_xyz((7, 9, 1), (0, 0, 0)) == (7, 9, 1)


def test_add_xyz_is_commutative() -> None:
    assert add_xyz((1, 2, 3), (4, 5, 6)) == add_xyz((4, 5, 6), (1, 2, 3))


def test_add_xy_rejects_wrong_length() -> None:
    with pytest.raises(AssertionError):
        add_xy((1, 2, 3), (4, 5))  # type: ignore[arg-type]


def test_add_xyz_rejects_wrong_length() -> None:
    with pytest.raises(AssertionError):
        add_xyz((1, 2, 3), (4, 5))  # type: ignore[arg-type]


def test_sub_xy() -> None:
    assert sub_xy((1, 2), (3, -5)) == (-2, 7)


def test_sub_xy_zero_is_identity() -> None:
    assert sub_xy((7, 9), (0, 0)) == (7, 9)


def test_sub_xy_is_not_commutative() -> None:
    assert sub_xy((1, 2), (3, 4)) != sub_xy((3, 4), (1, 2))


def test_sub_xy_negative_values() -> None:
    assert sub_xy((-1, -2), (-3, -4)) == (2, 2)


def test_sub_xyz() -> None:
    assert sub_xyz((1, 2, 3), (4, -5, 6)) == (-3, 7, -3)


def test_sub_xyz_zero_is_identity() -> None:
    assert sub_xyz((7, 9, 1), (0, 0, 0)) == (7, 9, 1)


def test_sub_xyz_is_not_commutative() -> None:
    assert sub_xyz((1, 2, 3), (4, 5, 6)) != sub_xyz((4, 5, 6), (1, 2, 3))


def test_sub_xy_rejects_wrong_length() -> None:
    with pytest.raises(AssertionError):
        sub_xy((1, 2, 3), (4, 5))  # type: ignore[arg-type]


def test_sub_xyz_rejects_wrong_length() -> None:
    with pytest.raises(AssertionError):
        sub_xyz((1, 2, 3), (4, 5))  # type: ignore[arg-type]
