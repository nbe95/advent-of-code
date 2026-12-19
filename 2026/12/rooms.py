from collections import deque
from dataclasses import dataclass

from common.constants import DIRECTIONS, OPPOSING_DIRECTIONS
from common.grid import Grid


@dataclass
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


@dataclass(frozen=True)
class RoomJunction:
    """----- SPOILER WARNING! -----

    In this task, it all comes down to simple junctions between rooms connecting either none
    (i.e. dead end) or exactly 2 (!) directions with each other (straight line or L shape).
    This data structure keeps track of which rooms (either mundane or recursive) are connected and
    how much steps are involved to reach the next one."""

    connects: set[str]
    cost: int

    def __post_init__(self):
        assert len(self.connects) == 2


def simplify_mundane(grid: Grid[str]) -> RoomJunction | None:
    central_openings: dict[tuple[int, int], str] = {
        (grid.width // 2, 0): "t",
        (grid.width - 1, grid.height // 2): "r",
        (grid.width // 2, grid.height - 1): "b",
        (0, grid.height // 2): "l",
    }

    for opening, opening_key in central_openings.items():
        if grid.get(*opening) != ".":
            continue

        to_be_checked: deque[tuple[int, int, int]] = deque([(*opening, 1)])
        visited: set[tuple[int, int]] = {opening}

        while to_be_checked:
            x, y, cost = to_be_checked.popleft()
            for delta_x, delta_y in DIRECTIONS.values():

                neighbor: tuple[int, int] = x + delta_x, y + delta_y
                if (
                    not grid.in_bounds(*neighbor)
                    or grid.get(*neighbor) != "."
                    or neighbor in visited
                ):
                    continue

                to_be_checked.append((*neighbor, cost + 1))
                visited.add(neighbor)

                # Found exit, directly return
                if neighbor in central_openings.keys():
                    return RoomJunction({opening_key, central_openings[neighbor]}, cost)

    return None


def simplify_recursive(
    all_rooms: dict[str, Room], target: str, junctions: dict[str, RoomJunction]
) -> RoomJunction | None:
    grid: Room = all_rooms[target].recursive

    central_openings: dict[tuple[int, int], str] = {
        (grid.width // 2, 0): "t",
        (grid.width - 1, grid.height // 2): "r",
        (grid.width // 2, grid.height - 1): "b",
        (0, grid.height // 2): "l",
    }

    for opening, opening_key in central_openings.items():
        opening_junc: RoomJunction | None = junctions[grid[opening]]
        if opening_junc is None or opening_key not in opening_junc.connects:
            continue

        # Crawl each accessible room iteratively...
        valid_path: bool = True
        came_from: str = opening_key
        room_x, room_y = opening
        junc: RoomJunction = opening_junc
        cost: int = opening_junc.cost

        while valid_path:
            next_direction: str = (junc.connects - {came_from}).pop()
            delta_x, delta_y = DIRECTIONS[next_direction]

            neighbor: tuple[int, int] = room_x + delta_x, room_y + delta_y
            if not grid.in_bounds(*neighbor):
                valid_path = False
                break

            neighbor_junc: RoomJunction | None = junctions[grid[*neighbor]]
            if not isinstance(neighbor_junc, RoomJunction):
                valid_path = False
                break

            if OPPOSING_DIRECTIONS[next_direction] not in neighbor_junc.connects:
                valid_path = False
                break

            if neighbor != opening and neighbor in central_openings:
                return RoomJunction(
                    set([opening_key, next_direction]), cost + neighbor_junc.cost + 1
                )

            came_from = OPPOSING_DIRECTIONS[next_direction]
            room_x, room_y = neighbor
            junc = neighbor_junc
            cost += neighbor_junc.cost + 1

    return None


def simplify(all_rooms: dict[str, Room], target: str, recursive_expandions: int) -> int:

    for _ in range(recursive_expandions):

        simplify_recursive(all_rooms, target)
