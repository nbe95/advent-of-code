from dataclasses import dataclass

from common.grid import Grid


@dataclass(frozen=True)
class Room:
    recursive: Grid[str]
    mundane: Grid[str]

    @classmethod
    def from_lines(cls, lines: list[str]) -> tuple[str, "Room"]:
        room_size: int = (len(lines) - 3) // 2
        name = lines[0][6:-2]
        return name, cls(
            recursive=Grid([list(l) for l in lines[2 : 2 + room_size]]),
            mundane=Grid([list(l) for l in lines[room_size + 3 :]]),
        )


def parse_input(lines: str) -> dict[str, Room]:
    return dict(Room.from_lines(b.splitlines()) for b in lines.split("\n\n\n"))


def expand(rooms: dict[str, Room], target: str, recursive_mode: bool) -> Grid[str]:
    parent: Grid[str] = rooms[target].recursive
    expanded: list[list[str]] = []

    for y in range(parent.height**2):
        expanded.append([])
        for x in range(parent.width**2):
            parent_x: int = x // parent.width
            parent_y: int = y // parent.height

            child_x: int = x % parent.width
            child_y: int = y % parent.height
            child_room: Room = rooms[parent[parent_x, parent_y]]
            child: Grid[str] = child_room.recursive if recursive_mode else child_room.mundane

            expanded[-1].append(child[child_x, child_y])
    return Grid(expanded)
