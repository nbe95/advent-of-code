from common.grid import Grid


class Mainboard(Grid[str]):
    def solve_by_deduction(self) -> None:
        changed: bool = True
        while changed:
            changed = False
            for x, y, tile in iter(self):
                if tile != ".":
                    continue

                possible_tiles: set[str] = self._get_possible_tiles(x, y)
                if len(possible_tiles) == 1:
                    self.set(x, y, possible_tiles.pop())
                    changed = True

    def _get_possible_tiles(self, x: int, y: int) -> set[str]:
        if self[x, y] != ".":
            return set()

        # Get direct neighbors
        top: str | None = self.get(x, y - 1)
        bottom: str | None = self.get(x, y + 1)
        left: str | None = self.get(x - 1, y)
        right: str | None = self.get(x + 1, y)

        # Check neighbors for each individual possibility
        possible: set[str] = set()
        if (
            top in (".", "|", "F", "7")
            and bottom in (".", "|", "L", "J")
            and left not in ("-", "F", "L")
            and right not in ("-", "7", "J")
        ):
            possible.add("|")
        if (
            left in (".", "-", "F", "L")
            and right in (".", "-", "7", "J")
            and top not in ("|", "F", "7")
            and bottom not in ("|", "L", "J")
        ):
            possible.add("-")

        if (
            right in (".", "-", "7", "J")
            and bottom in (".", "|", "L", "J")
            and not left in ("-", "F", "L")
            and not top in ("|", "F", "7")
        ):
            possible.add("F")
        if (
            left in (".", "-", "F", "L")
            and bottom in (".", "|", "L", "J")
            and not right in ("-", "7", "J")
            and not top in ("|", "F", "7")
        ):
            possible.add("7")
        if (
            right in (".", "-", "7", "J")
            and top in (".", "|", "F", "7")
            and not left in ("-", "F", "L")
            and not bottom in ("|", "L", "J")
        ):
            possible.add("L")
        if (
            left in (".", "-", "F", "L")
            and top in (".", "|", "F", "7")
            and not right in ("-", "7", "J")
            and not bottom in ("|", "L", "J")
        ):
            possible.add("J")

        return possible

    def calc_print_time(self) -> int:
        cost_table: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

        total: int = 0
        for x, y, tile in iter(self):
            if tile in cost_table:
                pos_factor: int = 1 + x * 1000 + y
                total += cost_table[tile] * pos_factor

        return total
