"""Advent of Code - 2024-12-05"""

from pages import Update, parse_input, sum_middle_pages

from common import AocInput


def main() -> None:
    with AocInput() as input:
        ruleset, updates = parse_input(input.read())
        print(f"Read {len(ruleset)} rules and {len(updates)} updates.")

        valid: list[Update] = list(filter(lambda u: u.is_valid(ruleset), updates))
        valid_sum: int = sum_middle_pages(valid)
        print(f"Sum of middle pages for all valid updates: {valid_sum}")

        corrected: list[Update] = list(filter(lambda u: not u.is_valid(ruleset), updates))
        for update in corrected:
            update.correct_order(ruleset)
        corrected_sum: int = sum_middle_pages(corrected)
        print(f"Sum off middle pages for corrected updates: {corrected_sum}")


if __name__ == "__main__":
    main()
