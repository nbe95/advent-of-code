from dataclasses import dataclass


@dataclass(frozen=True)
class Tree:
    x: int
    y: int


class TreeMap:
    def __init__(self, width: int, height: int, trees: set[Tree]) -> None:
        self.width: int = width
        self.height: int = height
        self.trees: set[Tree] = trees

    @classmethod
    def from_lines(cls, lines: list[str]) -> "TreeMap":
        trees = {
            Tree(x, y) for y, line in enumerate(lines) for x, char in enumerate(line) if char == "#"
        }
        return cls(len(lines[0]), len(lines), trees)

    def count_squares(self) -> int:
        total: int = 0
        for tree in self.trees:
            # Only compare against trees with higher coordinates
            for compare in filter(lambda t: t.x > tree.x and t.y > tree.y, self.trees):
                width: int = compare.x - tree.x
                height: int = compare.y - tree.y

                # Check 1: Width equals height?
                if width != height:
                    continue

                # Check 2: Remaining corner points available?
                if Tree(tree.x + width, tree.y) not in self.trees:
                    continue
                if Tree(tree.x, tree.y + height) not in self.trees:
                    continue

                # Still here? Congrats, this is a square!
                total += 1

        return total
