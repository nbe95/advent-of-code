from room import Room

from common.constants import BORDERS, DIRECTIONS, OPPOSING_DIRECTIONS
from common.grid import Grid


class RoomJunction(dict[frozenset[str], int]):
    """Helper class for a directional pair (e.g. 'tr', top -> right and vice versa) and its cost."""

    @property
    def directions(self) -> frozenset[str]:
        return frozenset().union(*self)

    def cost_between(self, a: str, b: str) -> int | None:
        return self.get(frozenset((a, b)))

    def exits_from(self, entry: str) -> dict[str, int]:
        return {next(iter(pair - {entry})): cost for pair, cost in self.items() if entry in pair}

    def __str__(self) -> str:
        return BORDERS.get(self.directions, ".")


def simplify_mundane(grid: Grid[str]) -> RoomJunction:
    # Check from each room opening
    central_openings: dict[tuple[int, int], str] = {
        (grid.width // 2, 0): "t",
        (grid.width - 1, grid.height // 2): "r",
        (grid.width // 2, grid.height - 1): "b",
        (0, grid.height // 2): "l",
    }

    connections: RoomJunction = RoomJunction()
    for start, start_direction in central_openings.items():
        # If entry is blocked, continue
        if grid.get(*start) != ".":
            continue

        # Stack of rooms (x, y, cost) to be checked next and set of rooms already seen
        to_be_checked: list[tuple[int, int, int]] = [(*start, 1)]
        visited: set[tuple[int, int]] = {start}

        while to_be_checked:
            x, y, cost = to_be_checked.pop()

            # Check each neighbor room
            for delta_x, delta_y in DIRECTIONS.values():

                # Neighbor valid and not yet seen?
                neighbor: tuple[int, int] = x + delta_x, y + delta_y
                if (
                    not grid.in_bounds(*neighbor)
                    or grid.get(*neighbor) != "."
                    or neighbor in visited
                ):
                    continue

                # Found an exit? Add direction pair and cost to connections
                if neighbor in central_openings:
                    pair: frozenset[str] = frozenset(start_direction + central_openings[neighbor])
                    connections[pair] = min(cost, connections.get(pair, cost))
                    continue

                # Continue with next valid neighbor rooms
                to_be_checked.append((*neighbor, cost + 1))
                visited.add(neighbor)

    return connections


def simplify_recursive(grid: Grid[str], junctions: dict[str, RoomJunction]) -> RoomJunction:
    # Check from each room opening
    central_openings: dict[tuple[int, int], str] = {
        (grid.width // 2, 0): "t",
        (grid.width - 1, grid.height // 2): "r",
        (grid.width // 2, grid.height - 1): "b",
        (0, grid.height // 2): "l",
    }

    connections: RoomJunction = RoomJunction()
    for start, start_direction in central_openings.items():

        start_junc: RoomJunction = junctions[grid[start]]
        if start_direction not in start_junc.directions:
            continue

        # Stack of rooms (position, direction, cost, visited) to be checked next
        to_be_checked = [(start, start_direction, 0, {start})]
        while to_be_checked:
            pos, entry, cost, visited = to_be_checked.pop()
            junc: RoomJunction = junctions[grid[pos]]

            # Search every accessible exit from this room
            for exit_dir, exit_cost in junc.exits_from(entry).items():
                delta_x, delta_y = DIRECTIONS[exit_dir]

                # Neighbor valid and not yet seen?
                neighbor: tuple[int, int] = pos[0] + delta_x, pos[1] + delta_y
                if not grid.in_bounds(*neighbor) or neighbor in visited:
                    continue

                # Neighbor accessible (our exit = their entrance)?
                neighbor_junc: RoomJunction = junctions[grid[neighbor]]
                came_from: str = OPPOSING_DIRECTIONS[exit_dir]
                if came_from not in neighbor_junc.directions:
                    continue

                # Add cost for this room to total
                steps: int = cost + exit_cost + 1

                # Found an exit? Add direction pair and cost to connections
                if neighbor in central_openings:
                    out_dir: str = central_openings[neighbor]
                    end_cost: int | None = neighbor_junc.cost_between(came_from, out_dir)
                    if end_cost is not None:
                        pair: frozenset[str] = frozenset({start_direction, out_dir})
                        total: int = steps + end_cost
                        connections[pair] = min(connections.get(pair, total), total)
                    continue

                # Continue with next valid neighbor rooms
                to_be_checked.append((neighbor, came_from, steps, visited | {neighbor}))

    return RoomJunction(connections)


def simplify(all_rooms: dict[str, Room], target: str, recursive_expansions: int) -> int:
    # First, one mundane expansion for each room
    junctions: dict[str, RoomJunction] = {
        name: simplify_mundane(room.mundane) for name, room in all_rooms.items()
    }

    # Then, (n+1) recursive expansions
    for _ in range(recursive_expansions + 1):
        junctions = {
            name: simplify_recursive(all_rooms[name].recursive, junctions) for name in junctions
        }

    return junctions[target].cost_between("l", "r") or 0


def junction_grid_to_str(grid: Grid[str], junctions: dict[str, RoomJunction]) -> str:
    """Return a simplified grid of junctions as a string. Very useful for debugging..."""

    result: list[str] = []
    for y in range(grid.height):
        result.append("")
        for x in range(grid.width):
            result[-1] += str(junctions[grid[x, y]])
    return "\n".join(result)
