import pytest
from password import Password


@pytest.fixture
def password():
    return Password.from_input("""\
Seed: abcde
Password start: 60
Password length: 8""".splitlines())


def test_parse_input(password: Password) -> None:
    assert password == Password("abcde", 60, 8)


def test_password_generation(password: Password) -> None:
    assert password.generate() == "dceacbed"


def test_password_generation_for_huge_start() -> None:
    password = Password("abcde", 100000000000060, 8)
    assert password.generate_by_backtracking() == "edebcaac"
