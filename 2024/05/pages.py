from dataclasses import dataclass


@dataclass
class Update:
    pages: list[int]

    def is_valid(self, ruleset: set[tuple[int, int]]) -> bool:
        for before, after in ruleset:
            if not all(page in self.pages for page in (before, after)):
                continue

            if self.pages.index(before) > self.pages.index(after):
                return False

        return True

    @property
    def middle_page(self) -> int:
        return self.pages[len(self.pages) // 2]

    def correct_order(self, ruleset: set[tuple[int, int]]) -> None:
        pages_to_order: list[int] = self.pages[:]
        self.pages.clear()

        # Idea: Place each page number one by one so that every rule is fulfilled
        for page in pages_to_order:
            for index in range(len(self.pages) + 1):
                candidate: list[int] = self.pages[:]
                candidate.insert(index, page)
                if Update(candidate).is_valid(ruleset):
                    self.pages = candidate
                    break


def parse_input(text: str) -> tuple[set[tuple[int, int]], list[Update]]:
    str_rules, str_updates = text.split("\n\n", 1)

    ruleset: set[tuple[int, int]] = set(
        (int(before), int(after))
        for before, after in (rule.split("|", 1) for rule in str_rules.splitlines())
    )

    updates: list[Update] = [
        Update(list(map(int, line.split(",")))) for line in str_updates.splitlines()
    ]

    return ruleset, updates


def sum_middle_pages(updates: list[Update]) -> int:
    return sum(update.middle_page for update in updates)
