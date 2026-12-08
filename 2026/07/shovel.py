from dataclasses import dataclass
from enum import Enum

import numpy as np


class NodeType(Enum):
    AT = 0
    RELATIVE = 1
    BETWEEN = 2


@dataclass
class Node:
    type: NodeType
    coords: tuple[int, int] | None = None
    offset: tuple[int, int] | None = None
    depends_on: tuple[str, ...] = ()

    @property
    def is_resolved(self) -> bool:
        return self.coords is not None


class ShovelInstructions:

    def __init__(self, nodes: dict[str, list[Node]]) -> None:
        self._nodes: dict[str, list[Node]] = nodes

    @classmethod
    def from_lines(cls, lines: list[str]) -> "ShovelInstructions":
        nodes: dict[str, list[Node]] = {}
        for line in lines:
            name, desc = line.split(" is ", 1)

            if desc.startswith("at"):
                x, y = map(int, desc[3:].split(","))
                node = Node(NodeType.AT, (x, y))

            elif "from" in desc:
                offsets, _, related = desc.split()
                dx, dy = map(int, offsets.split(","))
                node = Node(NodeType.RELATIVE, offset=(dx, dy), depends_on=(related,))

            elif desc.startswith("between"):
                between: tuple[str, ...] = tuple(desc[8:].split(" and "))
                node = Node(NodeType.BETWEEN, depends_on=between)

            else:
                raise ValueError(f"Cannot parse line '{line}'.")

            nodes.setdefault(name, []).append(node)

        return cls(nodes)

    def __getitem__(self, name: str) -> list[Node]:
        return self._nodes[name]

    def resolve_recursive(self, target: str = "SHOVEL") -> tuple[int, int]:
        node: Node = self[target][-1]
        if node.is_resolved:
            assert node.coords is not None
            return node.coords

        match node.type:
            case NodeType.RELATIVE:
                assert node.offset is not None
                x, y = self.resolve_recursive(node.depends_on[0])
                node.coords = (x + node.offset[0], y + node.offset[1])

            case NodeType.BETWEEN:
                (x1, y1), (x2, y2) = (self.resolve_recursive(d) for d in node.depends_on)
                node.coords = ((x1 + x2) // 2, (y1 + y2) // 2)

            case _:
                raise ValueError(f"Invalid node type: {node}")

        return node.coords

    def resolve_linear(self, target: str = "SHOVEL") -> tuple[int, int]:
        # Create a linear equation system matrix to match all definitions, for example:
        #
        # | Definition            | A  | B  | C  | D  | E  | F  | G  | H  | SHOVEL | x     | y     |
        # |-----------------------|----|----|----|----|----|----|----|----|--------|-------|-------|
        # | A is at 10606,13707   |  1 |  0 |  0 |  0 |  0 |  0 |  0 |  0 |      0 | 10606 | 13707 |
        # | B is +17,-161 from A  | -1 |  1 |  0 |  0 |  0 |  0 |  0 |  0 |      0 |    17 |  -161 |
        # | C is -91,+60 from D   |  0 |  0 |  1 | -1 |  0 |  0 |  0 |  0 |      0 |   -91 |    60 |
        # | E is at 10379,13888   |  0 |  0 |  0 |  0 |  1 |  0 |  0 |  0 |      0 | 10379 | 13888 |
        # | G is +0,-0 from H     |  0 |  0 |  0 |  0 |  0 |  0 |  1 | -1 |      0 |     0 |     0 |
        # | SH is between F and C |  0 |  0 | -1 |  0 |  0 | -1 |  0 |  0 |      2 |     0 |     0 |
        # | F is at 9960,13817    |  0 |  0 |  0 |  0 |  0 |  1 |  0 |  0 |      0 |  9960 | 13817 |
        # | D is between E and B  |  0 | -1 |  0 |  2 | -1 |  0 |  0 |  0 |      0 |     0 |     0 |

        # Create column for any name
        names = set(self._nodes)
        for definitions in self._nodes.values():
            for node in definitions:
                names.update(node.depends_on)
        idx = {name: i for i, name in enumerate(sorted(names))}

        # Add one row per definition
        rows, rhs = [], []
        for name, definitions in self._nodes.items():
            for node in definitions:
                row = np.zeros(len(idx))
                match node.type:
                    case NodeType.AT:
                        row[idx[name]] = 1
                        rhs.append(node.coords)
                    case NodeType.RELATIVE:
                        row[idx[name]] = 1
                        row[idx[node.depends_on[0]]] -= 1
                        rhs.append(node.offset)
                    case NodeType.BETWEEN:
                        a, b = node.depends_on
                        row[idx[name]] = 2
                        row[idx[a]] -= 1
                        row[idx[b]] -= 1
                        rhs.append((0, 0))
                rows.append(row)

        # Finally, solve linear equation system
        solution, *_ = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)
        x, y = solution[idx[target]]
        return tuple(map(round, (x, y)))
