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
        for point1 in self.trees:
            # Only compare against trees with higher coordinates
            for point3 in filter(lambda t: t.x > point1.x and t.y > point1.y, self.trees):
                width: int = point3.x - point1.x
                height: int = point3.y - point1.y

                # Check 1: Width equals height?
                if width != height:
                    continue

                # Check 2: Remaining corner points available?
                point2 = Tree(point1.x + width, point1.y)
                point4 = Tree(point1.x, point1.y + height)
                if any(p not in self.trees for p in (point2, point4)):
                    continue

                # Still here? Congrats, this is a square!
                total += 1

        return total

    def count_rotated_squares(self) -> int:
        found: set[frozenset[Tree]] = set()
        for point1 in self.trees:
            # Only compare against trees with higher or equal coordinates
            for point2 in filter(
                lambda t: t != point1 and t.x >= point1.x and t.y >= point1.y, self.trees
            ):
                delta_x: int = point2.x - point1.x
                delta_y: int = point2.y - point1.y

                point3: Tree = Tree(point2.x + delta_y, point2.y - delta_x)
                point4: Tree = Tree(point3.x - delta_x, point3.y - delta_y)

                if all(p in self.trees for p in (point3, point4)):
                    found.add(frozenset([point1, point2, point3, point4]))

        return len(found)
