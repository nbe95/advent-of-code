from mul import filter_conditionals, multiply

INPUT: str = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"


def test_multiply() -> None:
    assert multiply(INPUT) == 161


def test_filter_conditionals() -> None:
    assert filter_conditionals(INPUT) == "xmul(2,4)&mul[3,7]!^?mul(8,5))"


def test_multiply_with_conditionals() -> None:
    assert multiply(filter_conditionals(INPUT)) == 48
