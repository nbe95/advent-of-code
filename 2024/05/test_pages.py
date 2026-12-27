import pytest
from pages import Update, parse_input, sum_middle_pages

INPUT: str = """\
47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47"""


@pytest.fixture
def ruleset() -> set[tuple[int, int]]:
    return parse_input(INPUT)[0]


@pytest.fixture
def updates() -> list[Update]:
    return parse_input(INPUT)[1]


def test_parse_input() -> None:
    ruleset, updates = parse_input(INPUT)

    assert ruleset == set(
        (
            (47, 53),
            (97, 13),
            (97, 61),
            (97, 47),
            (75, 29),
            (61, 13),
            (75, 53),
            (29, 13),
            (97, 29),
            (53, 29),
            (61, 53),
            (97, 53),
            (61, 29),
            (47, 13),
            (75, 47),
            (97, 75),
            (47, 61),
            (75, 61),
            (47, 29),
            (75, 13),
            (53, 13),
        )
    )
    assert updates == [
        Update([75, 47, 61, 53, 29]),
        Update([97, 61, 53, 29, 13]),
        Update([75, 29, 13]),
        Update([75, 97, 47, 61, 53]),
        Update([61, 13, 29]),
        Update([97, 13, 75, 29, 47]),
    ]


@pytest.mark.parametrize(
    ("update", "expected"),
    [
        (Update([75, 47, 61, 53, 29]), True),
        (Update([97, 61, 53, 29, 13]), True),
        (Update([75, 29, 13]), True),
        (Update([75, 97, 47, 61, 53]), False),
        (Update([61, 13, 29]), False),
        (Update([97, 13, 75, 29, 47]), False),
    ],
)
def test_is_update_valid(ruleset: set[tuple[int, int]], update: Update, expected: bool) -> None:
    assert update.is_valid(ruleset) == expected


def test_sum_middle_pages(ruleset: set[tuple[int, int]], updates: list[Update]) -> None:
    valid: list[Update] = list(filter(lambda u: u.is_valid(ruleset), updates))
    assert sum_middle_pages(valid) == 143


@pytest.mark.parametrize(
    ("update", "expected"),
    [
        (Update([75, 97, 47, 61, 53]), Update([97, 75, 47, 61, 53])),
        (Update([61, 13, 29]), Update([61, 29, 13])),
        (Update([97, 13, 75, 29, 47]), Update([97, 75, 47, 29, 13])),
    ],
)
def test_correct_order(ruleset: set[tuple[int, int]], update: Update, expected: Update) -> None:
    update.correct_order(ruleset)
    assert update == expected
