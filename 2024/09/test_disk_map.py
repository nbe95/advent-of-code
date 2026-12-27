import pytest
from disk_map import calc_checksum, expand_disk_map, move_upfront, move_upfront_whole_files


@pytest.mark.parametrize(
    ("dense", "expected"),
    [
        ("12345", "0..111....22222"),
        ("2333133121414131402", "00...111...2...333.44.5555.6666.777.888899"),
    ],
)
def test_expand_disk_map(dense: str, expected: str) -> None:
    assert expand_disk_map(dense) == list(expected)


@pytest.mark.parametrize(
    ("expanded", "expected"),
    [
        ("0..111....22222", "022111222......"),
        (
            "00...111...2...333.44.5555.6666.777.888899",
            "0099811188827773336446555566..............",
        ),
    ],
)
def test_move_upfront(expanded: str, expected: str) -> None:
    assert move_upfront(list(expanded)) == list(expected)


@pytest.mark.parametrize(
    ("expanded", "expected"),
    [
        (
            "00...111...2...333.44.5555.6666.777.888899",
            "00992111777.44.333....5555.6666.....8888..",
        ),
    ],
)
def test_move_upfront_whole_files(expanded: str, expected: str) -> None:
    assert move_upfront_whole_files(list(expanded)) == list(expected)


@pytest.mark.parametrize(
    ("moved", "expected"),
    [
        ("0099811188827773336446555566..............", 1928),
    ],
)
def test_calc_checksum(moved: str, expected: str) -> None:
    assert calc_checksum(list(moved)) == expected
