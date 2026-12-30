"""Advent of Code - 2024-12-10"""

from trail import HikingTrail

from common import AocInput


def main() -> None:
    with AocInput() as input:
        trail: HikingTrail = HikingTrail.from_str(input.read())
        print(f"Read {trail.width}x{trail.height} trail grid with {len(trail.heads)} heads.")

        score: int = trail.get_total_score()
        print(f"Total score is {score}.")

        rating: int = trail.get_total_rating()
        print(f"Total rating is {rating}.")


if __name__ == "__main__":
    main()
