import pytest
from equation import Equation


@pytest.mark.parametrize(
    ("input", "expected"),
    [
        ("190: 10 19", Equation(190, [10, 19])),
        ("3267: 81 40 27", Equation(3267, [81, 40, 27])),
        ("83: 17 5", Equation(83, [17, 5])),
        ("156: 15 6", Equation(156, [15, 6])),
        ("7290: 6 8 6 15", Equation(7290, [6, 8, 6, 15])),
        ("161011: 16 10 13", Equation(161011, [16, 10, 13])),
        ("192: 17 8 14", Equation(192, [17, 8, 14])),
        ("21037: 9 7 18 13", Equation(21037, [9, 7, 18, 13])),
        ("292: 11 6 16 20", Equation(292, [11, 6, 16, 20])),
    ],
)
def test_parse_equation(input: str, expected: Equation) -> None:
    assert Equation.from_str(input) == expected


@pytest.mark.parametrize(
    ("equation", "expected"),
    [
        (Equation.from_str("190: 10 19"), True),
        (Equation.from_str("3267: 81 40 27"), True),
        (Equation.from_str("83: 17 5"), False),
        (Equation.from_str("156: 15 6"), False),
        (Equation.from_str("7290: 6 8 6 15"), False),
        (Equation.from_str("161011: 16 10 13"), False),
        (Equation.from_str("192: 17 8 14"), False),
        (Equation.from_str("21037: 9 7 18 13"), False),
        (Equation.from_str("292: 11 6 16 20"), True),
    ],
)
def test_equation_is_solvable(equation: Equation, expected: bool) -> None:
    assert equation.is_solvable() == expected


@pytest.mark.parametrize(
    ("equation", "expected"),
    [
        (Equation.from_str("190: 10 19"), True),
        (Equation.from_str("3267: 81 40 27"), True),
        (Equation.from_str("83: 17 5"), False),
        (Equation.from_str("156: 15 6"), True),
        (Equation.from_str("7290: 6 8 6 15"), True),
        (Equation.from_str("161011: 16 10 13"), False),
        (Equation.from_str("192: 17 8 14"), True),
        (Equation.from_str("21037: 9 7 18 13"), False),
        (Equation.from_str("292: 11 6 16 20"), True),
    ],
)
def test_equation_is_solvable_with_concat(equation: Equation, expected: bool) -> None:
    assert equation.is_solvable(True) == expected
