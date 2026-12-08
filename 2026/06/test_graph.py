import pytest
from light_graph import LightGraph


@pytest.fixture
def grid():
    return LightGraph.from_lines("""\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".splitlines())


def test_input_parsing(grid: LightGraph) -> None:
    assert grid.num_lights == 9
    assert grid.num_connections == 12


def test_center_of_grid(grid: LightGraph) -> None:
    assert grid.get_center() == 6
