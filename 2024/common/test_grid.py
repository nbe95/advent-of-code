import pytest

from .grid import Grid


@pytest.fixture
def grid() -> Grid[str]:
    return Grid([["a", "b", "c"], ["d", "e", "f"]])


@pytest.fixture
def int_grid() -> Grid[int]:
    return Grid.from_str("123\n456", int)


def test_from_str_parses_chars_as_strings() -> None:
    g: Grid[str] = Grid.from_str("abc\ndef")
    assert g[0, 0] == "a"
    assert g[2, 1] == "f"


def test_from_str_with_parser() -> None:
    g: Grid[int] = Grid.from_str("123\n456", int)
    assert g[0, 0] == 1
    assert g[2, 1] == 6


def test_str_roundtrip() -> None:
    text = "abc\ndef"
    assert str(Grid.from_str(text)) == text


def test_can_copy_grid() -> None:
    g: Grid[str] = Grid.from_str("abc")
    h: Grid[str] = g.copy()
    g.set(0, 0, "X")
    assert g[0, 0] == "X"
    assert h[0, 0] == "a"


def test_width_and_height(grid: Grid[str]) -> None:
    assert grid.width == 3
    assert grid.height == 2


def test_in_bounds(grid: Grid[str]) -> None:
    assert grid.in_bounds(0, 0)
    assert grid.in_bounds(2, 1)
    assert not grid.in_bounds(3, 0)
    assert not grid.in_bounds(0, 2)
    assert not grid.in_bounds(-1, 0)
    assert not grid.in_bounds(0, -1)


def test_equal_grids_are_equal() -> None:
    assert Grid.from_str("abc\ndef") == Grid.from_str("abc\ndef")
    assert Grid.from_str("abc\ndef") != Grid.from_str("abc\ndeg")


def test_get_inside_bounds(grid: Grid[str]) -> None:
    assert grid.get(1, 0) == "b"


def test_get_outside_bounds_returns_fallback(grid: Grid[str]) -> None:
    assert grid.get(10, 10) is None
    assert grid.get(10, 10, "?") == "?"


def test_getitem(grid: Grid[str]) -> None:
    assert grid[1, 1] == "e"


def test_set_changes_value(grid: Grid[str]) -> None:
    grid.set(0, 1, "x")
    assert grid[0, 1] == "x"


def test_contains(grid: Grid[str]) -> None:
    assert "e" in grid
    assert "z" not in grid


def test_cells_yields_coordinates_and_values_in_row_order(grid: Grid[str]) -> None:
    assert list(grid.cells()) == [
        (0, 0, "a"),
        (1, 0, "b"),
        (2, 0, "c"),
        (0, 1, "d"),
        (1, 1, "e"),
        (2, 1, "f"),
    ]


def test_iter_equals_cells(grid: Grid[str]) -> None:
    assert list(iter(grid)) == list(grid.cells())


def test_count() -> None:
    g: Grid[str] = Grid([["a", "a"], ["b", "a"]])
    assert g.count("a") == 3
    assert g.count("z") == 0


def test_find_returns_first_match() -> None:
    g: Grid[str] = Grid([["a", "x"], ["x", "x"]])
    assert g.find("x") == (1, 0)


def test_find_returns_none_when_missing(grid: Grid[str]) -> None:
    assert grid.find("z") is None


def test_find_all() -> None:
    g: Grid[str] = Grid([["a", "x"], ["x", "x"]])
    assert g.find_all("x") == [(1, 0), (0, 1), (1, 1)]


def test_find_all_no_match() -> None:
    g: Grid[str] = Grid([["a", "b"], ["c", "d"]])
    assert not g.find_all("x")


def test_find_iter_matches_find_all() -> None:
    g: Grid[str] = Grid([["a", "x"], ["x", "x"]])
    assert list(g.find_iter("x")) == g.find_all("x")


def test_flip_horizontal(grid: Grid[str]) -> None:
    assert str(grid.flip_horizontal()) == "cba\nfed"


def test_flip_vertical(grid: Grid[str]) -> None:
    assert str(grid.flip_vertical()) == "def\nabc"


def test_rotate_cw_swaps_dimensions(grid: Grid[str]) -> None:
    rotated = grid.rotate_cw()
    assert rotated.width == 2
    assert rotated.height == 3
    assert str(rotated) == "da\neb\nfc"


def test_flips_and_rotation_do_not_modify_original(grid: Grid[str]) -> None:
    original = str(grid)
    grid.flip_horizontal()
    grid.flip_vertical()
    grid.rotate_cw()
    assert str(grid) == original


def test_four_rotations_return_to_original(grid: Grid[str]) -> None:
    result = grid
    for _ in range(4):
        result = result.rotate_cw()
    assert str(result) == str(grid)


def test_int_grid_values_are_ints(int_grid: Grid[int]) -> None:
    assert int_grid[0, 0] == 1
    assert isinstance(int_grid[0, 0], int)
    assert int_grid[2, 1] == 6


def test_int_grid_dimensions(int_grid: Grid[int]) -> None:
    assert int_grid.width == 3
    assert int_grid.height == 2


def test_int_grid_contains_and_count(int_grid: Grid[int]) -> None:
    assert 5 in int_grid
    assert 7 not in int_grid
    assert int_grid.count(3) == 1


def test_int_grid_find(int_grid: Grid[int]) -> None:
    assert int_grid.find(5) == (1, 1)
    assert int_grid.find(9) is None


def test_int_grid_set_and_get(int_grid: Grid[int]) -> None:
    int_grid.set(0, 0, 9)
    assert int_grid.get(0, 0) == 9
    assert int_grid.get(10, 10, -1) == -1


def test_int_grid_rotate_cw(int_grid: Grid[int]) -> None:
    assert str(int_grid.rotate_cw()) == "41\n52\n63"


def test_int_grid_flip_horizontal(int_grid: Grid[int]) -> None:
    assert str(int_grid.flip_horizontal()) == "321\n654"
