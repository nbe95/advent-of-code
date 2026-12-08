import pytest
from shovel import Node, NodeType, ShovelGraph


@pytest.fixture
def sg():
    return ShovelGraph.from_lines("""\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines())


def test_input_parsing(sg: ShovelGraph) -> None:

    assert sg["A"] == Node(NodeType.AT, coords=(10606, 13707))
    assert sg["E"] == Node(NodeType.AT, coords=(10379, 13888))
    assert sg["F"] == Node(NodeType.AT, coords=(9960, 13817))

    assert sg["B"] == Node(NodeType.RELATIVE, offset=(17, -161), depends_on=("A",))
    assert sg["C"] == Node(NodeType.RELATIVE, offset=(-91, 60), depends_on=("D",))
    assert sg["G"] == Node(NodeType.RELATIVE, offset=(0, 0), depends_on=("H",))

    assert sg["SHOVEL"] == Node(NodeType.BETWEEN, depends_on=("F", "C"))
    assert sg["D"] == Node(NodeType.BETWEEN, depends_on=("E", "B"))

    assert not sg["B"].is_resolved
    assert not sg["SHOVEL"].is_resolved


def test_resolve(sg: ShovelGraph) -> None:
    assert sg.resolve_recursive() == (10185, 13797)
