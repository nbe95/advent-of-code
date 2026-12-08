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
