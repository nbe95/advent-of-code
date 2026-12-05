from treemap import TreeMap

map1a = TreeMap.from_lines("""\
#...#
.....
.....
.....
#...#""".split())

map1b = TreeMap.from_lines("""\
.#..#
.....
.....
.#..#
.....""".split())

map1c = TreeMap.from_lines("""\
.....
.....
.##..
.##..
.....""".split())

map1d = TreeMap.from_lines("""\
#.###
.##.#
##.##
.#.#.
.##.#""".split())

map2a = TreeMap.from_lines("""\
#..#
.##.
.##.
#..#""".split())

map2b = TreeMap.from_lines("""\
#...#
.....
..#.#
.....
#.#.#""".split())

map2c = TreeMap.from_lines("""\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""".split())

map2d = TreeMap.from_lines("""\
.##..
.##.#
.....
#.##.
..##.""".split())

map3a = TreeMap.from_lines("""\
#.#.#
.....
#.#.#
.....
#.#.#""".split())

map3b = TreeMap.from_lines("""\
#####
#####
#####
#####
#####""".split())


def test_parse_map() -> None:
    assert map1a.width == 5
    assert map1a.height == 5
    assert len(map1a.trees) == 4

    assert map1b.width == 5
    assert map1b.height == 5
    assert len(map1b.trees) == 4

    assert map1c.width == 5
    assert map1c.height == 5
    assert len(map1c.trees) == 4

    assert map1d.width == 5
    assert map1d.height == 5
    assert len(map1d.trees) == 16

    assert map2a.width == 4
    assert map2a.height == 4
    assert len(map2a.trees) == 8

    assert map2b.width == 5
    assert map2b.height == 5
    assert len(map2b.trees) == 7

    assert map2c.width == 7
    assert map2c.height == 7
    assert len(map2c.trees) == 8

    assert map2d.width == 5
    assert map2d.height == 5
    assert len(map2d.trees) == 10

    assert map3a.width == 5
    assert map3a.height == 5
    assert len(map3a.trees) == 9

    assert map3b.width == 5
    assert map3b.height == 5
    assert len(map3b.trees) == 25


def test_count_squares() -> None:
    assert map1a.count_squares() == 1
    assert map1b.count_squares() == 1
    assert map1c.count_squares() == 1
    assert map1d.count_squares() == 1

    assert map2a.count_squares() == 2
    assert map2b.count_squares() == 2
    assert map2c.count_squares() == 2
    assert map2d.count_squares() == 2

    assert map3a.count_squares() == 5
    assert map3b.count_squares() == 30


map4a = TreeMap.from_lines("""\
#...#
.....
.....
.....
#...#""".split())

map4b = TreeMap.from_lines("""\
.#...
....#
.....
#....
...#.""".split())

map4c = TreeMap.from_lines("""\
..#..
.....
#...#
.....
..#..""".split())

map4d = TreeMap.from_lines("""\
....#..
.......
#......
.......
......#
.......
..#....""".split())

map5a = TreeMap.from_lines("""\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""".split())

map5b = TreeMap.from_lines("""\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""".split())

map6a = TreeMap.from_lines("""\
#.###
.##.#
##.##
.#.#.
.##.#""".split())

map6b = TreeMap.from_lines("""\
#######
#######
#######
#######
#######
#######
#######""".split())


def test_count_rotated_squares() -> None:
    assert map4a.count_rotated_squares() == 1
    assert map4b.count_rotated_squares() == 1
    assert map4c.count_rotated_squares() == 1
    assert map4d.count_rotated_squares() == 1

    assert map5a.count_rotated_squares() == 6
    assert map5b.count_rotated_squares() == 6

    assert map6a.count_rotated_squares() == 5
    assert map6b.count_rotated_squares() == 196
