from dataclasses import dataclass
from typing import Callable

from common.grid import Grid


@dataclass
class Room:
    recursive: Grid[str]
    mundane: Grid[str]

    @classmethod
    def from_lines(cls, lines: list[str]) -> tuple[str, "Room"]:
        assert len(lines) == 13, "Got an invalid line definition."

        name = lines[0][6:-2]
        return name, cls(
            recursive=Grid([list(l) for l in lines[2:7]]),
            mundane=Grid([list(l) for l in lines[8:13]]),
        )


def parse_input(lines: str) -> dict[str, Room]:
    return dict(Room.from_lines(b.splitlines()) for b in lines.split("\n\n\n"))


def expand_recursively(rooms: dict[str, Room], target: str) -> Grid[str]:
    return _expand(rooms, target, lambda r: r.recursive)


def expand_mundanely(rooms: dict[str, Room], target: str) -> Grid[str]:
    return _expand(rooms, target, lambda r: r.mundane)


def _expand(
    rooms: dict[str, Room], target: str, switch_func: Callable[[Room], Grid[str]]
) -> Grid[str]:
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

            expanded[-1].append(switch_func(child_room)[child_x, child_y])
    return Grid(expanded)


def calc_fewest_steps_mundane(grid: Grid[str]) -> int:
    return 0
