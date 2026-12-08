import pytest
from shovel import Node, NodeType, ShovelInstructions


@pytest.fixture
def si():
    return ShovelInstructions.from_lines("""\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines())


@pytest.fixture
def dup():
    return ShovelInstructions.from_lines("""\
A is at 0,0
B is +2,+2 from X
B is +4,+4 from A""".splitlines())


def test_input_parsing(si: ShovelInstructions) -> None:
    assert si["A"] == [Node(NodeType.AT, coords=(10606, 13707))]
    assert si["E"] == [Node(NodeType.AT, coords=(10379, 13888))]
    assert si["F"] == [Node(NodeType.AT, coords=(9960, 13817))]

    assert si["B"] == [Node(NodeType.RELATIVE, offset=(17, -161), depends_on=("A",))]
    assert si["C"] == [Node(NodeType.RELATIVE, offset=(-91, 60), depends_on=("D",))]
    assert si["G"] == [Node(NodeType.RELATIVE, offset=(0, 0), depends_on=("H",))]

    assert si["SHOVEL"] == [Node(NodeType.BETWEEN, depends_on=("F", "C"))]
    assert si["D"] == [Node(NodeType.BETWEEN, depends_on=("E", "B"))]

    assert not si["B"][0].is_resolved
    assert not si["SHOVEL"][0].is_resolved


def test_resolve_recursive(si: ShovelInstructions) -> None:
    assert si.resolve_recursive() == (10185, 13797)


def test_resolve_recursive_duplicate_and_undefined(dup: ShovelInstructions) -> None:
    with pytest.raises(KeyError):
        dup.resolve_recursive("X")


def test_resolve_linear(si: ShovelInstructions) -> None:
    assert si.resolve_linear() == (10185, 13797)


def test_resolve_linear_duplicate_and_undefined(dup: ShovelInstructions) -> None:
    assert dup.resolve_linear("B") == (4, 4)
    assert dup.resolve_linear("X") == (2, 2)
