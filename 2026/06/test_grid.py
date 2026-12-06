from grid import LightGrid

grid = LightGrid.from_lines("""\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".split())


def test_input_parsing() -> None:
    assert grid.num_lights == 9
    assert grid.num_connections == 12


def test_center_of_grid() -> None:
    assert grid.get_center() == 6
