"""Advent of Code - 2024-12-12"""

from garden import Garden

from common import AocInput


def main() -> None:
    with AocInput() as input:
        garden: Garden = Garden.from_str(input.read())
        regions: int = len(garden.parse_regions())
        print(f"Read {garden.width}x{garden.height} garden with {regions} distinct regions.")

        price: int = garden.calc_price_per_perimeter()
        print(f"Total price per perimeter for this garden is {price}.")

        price = garden.calc_price_per_side()
        print(f"Total price per side for this garden is {price}.")


if __name__ == "__main__":
    main()
