from pathlib import Path

import pytest
from mazes import Maze, MazesRegion, solve_with_astar

REGIONS_DIR = Path(__file__).parent / "test_regions"


def load_regions(name: str) -> list[MazesRegion]:
    return MazesRegion.parse_input((REGIONS_DIR / f"{name}.txt").read_text())


def load_region(name: str) -> MazesRegion:
    return MazesRegion.from_str((REGIONS_DIR / f"{name}.txt").read_text())


@pytest.fixture
def region() -> MazesRegion:
    return load_region("1")


def test_parse_maze_input() -> None:
    all_regions: list[MazesRegion] = load_regions("all")
    region_1: MazesRegion = load_region("1")
    region_2: MazesRegion = load_region("2")
    region_3: MazesRegion = load_region("3")

    assert all_regions == [region_1, region_2, region_3]


def test_parse_maze_regions(region: MazesRegion) -> None:
    mazes: list[Maze] = [
        Maze.from_str("""\
#######
#@#...#
#.#.#.#
#...#.#
#.#####
#....S#
#######"""),
        Maze.from_str("""\
#######
#@....#
#.###.#
#.#.#.#
#.#.#.#
#...#S#
#######"""),
        Maze.from_str("""\
#######
#@....#
#.#####
#.#...#
#.#.#.#
#...#S#
#######"""),
    ]

    assert region.get_mazes() == mazes


def test_solve_maze(region: MazesRegion) -> None:
    mazes: list[Maze] = region.get_mazes()
    assert len(solve_with_astar([mazes[0]])) == 8
    assert len(solve_with_astar([mazes[1]])) == 8
    assert len(solve_with_astar([mazes[2]])) == 12


def test_solve_maze_regions() -> None:
    region1: MazesRegion = load_region("1")
    region2: MazesRegion = load_region("2")
    region3: MazesRegion = load_region("3")
    assert len(solve_with_astar(region1.get_mazes())) == 21
    assert len(solve_with_astar(region2.get_mazes())) == 16
    assert len(solve_with_astar(region3.get_mazes())) == 34
