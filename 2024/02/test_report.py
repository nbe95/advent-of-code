import pytest
from report import Report


def test_parse_input() -> None:
    lines: list[str] = """\
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9""".splitlines()

    assert Report.from_str(lines[0]) == Report([7, 6, 4, 2, 1])
    assert Report.from_str(lines[1]) == Report([1, 2, 7, 8, 9])
    assert Report.from_str(lines[2]) == Report([9, 7, 6, 2, 1])
    assert Report.from_str(lines[3]) == Report([1, 3, 2, 4, 5])
    assert Report.from_str(lines[4]) == Report([8, 6, 4, 4, 1])
    assert Report.from_str(lines[5]) == Report([1, 3, 6, 7, 9])


@pytest.mark.parametrize(
    ("report", "expected"),
    [
        (Report([7, 6, 4, 2, 1]), True),
        (Report([1, 2, 7, 8, 9]), False),
        (Report([9, 7, 6, 2, 1]), False),
        (Report([1, 3, 2, 4, 5]), False),
        (Report([8, 6, 4, 4, 1]), False),
        (Report([1, 3, 6, 7, 9]), True),
    ],
)
def test_is_safe(report: Report, expected: bool) -> None:
    assert report.is_safe == expected


@pytest.mark.parametrize(
    ("report", "expected"),
    [
        (Report([7, 6, 4, 2, 1]), True),
        (Report([1, 2, 7, 8, 9]), False),
        (Report([9, 7, 6, 2, 1]), False),
        (Report([1, 3, 2, 4, 5]), True),
        (Report([8, 6, 4, 4, 1]), True),
        (Report([1, 3, 6, 7, 9]), True),
    ],
)
def test_is_safe_with_exception(report: Report, expected: bool) -> None:
    assert report.is_safe_with_exception == expected
