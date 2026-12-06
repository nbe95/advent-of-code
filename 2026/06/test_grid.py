import pytest
from light_grid import LightGrid

FIXED = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


@pytest.fixture
def grid() -> LightGrid:
    return LightGrid([[4, 9, 2], [1, 6, 5], [3, 8, 7]])


def test_dimensions() -> None:
    g = LightGrid([[1, 2, 3], [4, 5, 6]])
    assert g.width == 3
    assert g.height == 2


def test_get_set_coordinates(grid: LightGrid) -> None:
    assert grid.get_coordinates(1) is None
    grid.set_coordinates(1, (11, 20))
    assert grid.get_coordinates(1) == (11, 20)


def test_relative_coordinates(grid: LightGrid) -> None:
    grid.set_coordinates(1, (11, 20))
    assert grid.get_coordinates(4) == (11, 19)
    assert grid.get_coordinates(7) == (13, 21)


def test_locate(grid: LightGrid) -> None:
    assert grid.locate(7, FIXED) == (12, 22)


def test_locate_anchor_keeps_its_position(grid: LightGrid) -> None:
    assert grid.locate(1, FIXED) == (11, 20)


def test_locate_returns_none_if_nothing_fits(grid: LightGrid) -> None:
    assert grid.locate(7, {1: (11, 20), 2: (12, 20)}) is None
