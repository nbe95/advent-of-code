from dataclasses import dataclass, field
from enum import Enum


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


class ShovelGraph:

    def __init__(self, nodes: dict[str, Node]) -> None:
        self._nodes: dict[str, Node] = nodes

    @classmethod
    def from_lines(cls, lines: list[str]) -> "ShovelGraph":
        nodes: dict[str, Node] = {}
        for line in lines:
            name, desc = line.split(" is ", 1)

            if desc.startswith("at"):
                x, y = map(int, desc[3:].split(","))
                nodes[name] = Node(NodeType.AT, (x, y))

            elif "from" in desc:
                offsets, _, related = desc.split()
                dx, dy = map(int, offsets.split(","))
                nodes[name] = Node(NodeType.RELATIVE, offset=(dx, dy), depends_on=(related,))

            elif desc.startswith("between"):
                related = tuple(desc[8:].split(" and "))
                nodes[name] = Node(NodeType.BETWEEN, depends_on=related)

            else:
                raise ValueError(f"Cannot parse line '{line}'.")

        return cls(nodes)

    def __getitem__(self, name: str) -> Node:
        return self._nodes[name]

    def resolve_recursive(self, target: str = "SHOVEL") -> tuple[int, int]:
        node: Node = self[target]
        if node.is_resolved:
            return node.coords

        match node.type:
            case NodeType.RELATIVE:
                x, y = self.resolve_recursive(node.depends_on[0])
                node.coords = (x + node.offset[0], y + node.offset[1])

            case NodeType.BETWEEN:
                (x1, y1), (x2, y2) = (self.resolve_recursive(d) for d in node.depends_on)
                node.coords = ((x1 + x2) // 2, (y1 + y2) // 2)

            case _:
                raise ValueError(f"Invalid node type: {node}")

        return node.coords
