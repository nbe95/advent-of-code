import pytest
from garden import Garden, Region


@pytest.fixture
def garden() -> Garden:
    return Garden.from_str("""\
RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE""")


def test_parse_regions(garden: Garden) -> None:
    regions: set[Region] = garden.parse_regions()
    assert {(r.name, r.price_per_perimeter) for r in regions} == {
        ("R", 216),
        ("I", 32),
        ("C", 392),
        ("F", 180),
        ("V", 260),
        ("J", 220),
        ("C", 4),
        ("E", 234),
        ("I", 308),
        ("M", 60),
        ("S", 24),
    }


def test_calc_total_price_per_perimeter(garden: Garden) -> None:
    assert garden.calc_price_per_perimeter() == 1930


def test_calc_total_price_per_side(garden: Garden) -> None:
    assert garden.calc_price_per_side() == 1206
