from collections import deque
from copy import deepcopy
from dataclasses import dataclass

from common.grid import Grid


@dataclass(frozen=True)
class TraceGroup:
    """Container for any group of connected traces and if they form a closed loop"""

    path: set[tuple[int, int]]
    is_closed_loop: bool

    @property
    def size(self) -> int:
        return len(self.path)


class Mainboard(Grid[str]):
    def solve_by_deduction(self) -> None:
        changed: bool = True
        while changed:
            changed = False
            for x, y, cell in iter(self):
                if cell != ".":
                    continue

                possible_cell: set[str] = self._get_possible_cells(x, y)
                if len(possible_cell) == 1:
                    self.set(x, y, possible_cell.pop())
                    changed = True

    def solve_all(self) -> bool:
        # First, solve by deduction
        self.solve_by_deduction()
        if self._has_incomplete_loops():
            return False

        # Get still undefined cells
        undefined_cells: list[tuple[int, int]] = [
            (x, y) for x, y, cell in iter(self) if cell == "."
        ]
        if not undefined_cells:
            # If nothing is left, grid ist valid if there's only one closed loop of traces
            groups: list[TraceGroup] = self._get_trace_groups()
            return len(groups) == 1 and groups[0].is_closed_loop

        # Sort still undefined cells by number of possibilities
        x, y = min(undefined_cells, key=lambda c: len(self._get_possible_cells(*c)))
        for cell in self._get_possible_cells(x, y):

            # Create branch and check if it is valid recursively
            branch = deepcopy(self)
            branch.set(x, y, cell)
            if branch.solve_all():

                # Accept all cells from this branch
                for bx, by, bcell in iter(branch):
                    self.set(bx, by, bcell)
                return True

        # No possible variants left -> invalid
        return False

    def _get_trace_groups(self) -> list[TraceGroup]:
        # top, bottom, left, right
        openings: dict[str, str] = {
            "|": "tb",
            "-": "rl",
            "F": "rb",
            "7": "lb",
            "L": "tr",
            "J": "tl",
        }
        directions: dict[str, tuple[int, int]] = {
            "t": (0, -1),
            "b": (0, 1),
            "r": (1, 0),
            "l": (-1, 0),
        }
        opposing: dict[str, str] = {"t": "b", "b": "t", "r": "l", "l": "r"}

        # Fetch traces to check and create a stack of already visited ones
        traces: list[tuple[int, int]] = [(x, y) for x, y, cell in iter(self) if cell in openings]
        visited: set[tuple[int, int]] = set()
        result: list[TraceGroup] = []
        for start in traces:
            if start in visited:
                continue
            stack: set[tuple[int, int]] = {start}
            queue: deque[tuple[int, int]] = deque([start])
            closed_loop: bool = True
            while queue:
                x, y = queue.popleft()

                # Check each trace in each direction
                for direction in openings[self[x, y]]:
                    delta_x, delta_y = directions[direction]
                    nx, ny = x + delta_x, y + delta_y

                    # Add direct neighbor to stack and queue to check
                    neighbor = self.get(nx, ny)
                    if neighbor not in openings or opposing[direction] not in openings[neighbor]:
                        closed_loop = False
                    elif (nx, ny) not in stack:
                        stack.add((nx, ny))
                        queue.append((nx, ny))

            # Add stack to visited cells and append to result
            visited |= stack
            result.append(TraceGroup(stack, closed_loop))
        return result

    def _has_incomplete_loops(self) -> bool:
        groups: list[TraceGroup] = self._get_trace_groups()
        total: int = sum(g.size for g in groups)
        has_open: bool = any(cell == "." for _, _, cell in iter(self))

        # A closed group is a dead end if it misses traces or if empty cells remain
        return any(g.is_closed_loop and (has_open or g.size < total) for g in groups)

    def _get_possible_cells(self, x: int, y: int) -> set[str]:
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
            and left not in ("-", "F", "L")
            and top not in ("|", "F", "7")
        ):
            possible.add("F")
        if (
            left in (".", "-", "F", "L")
            and bottom in (".", "|", "L", "J")
            and right not in ("-", "7", "J")
            and top not in ("|", "F", "7")
        ):
            possible.add("7")
        if (
            right in (".", "-", "7", "J")
            and top in (".", "|", "F", "7")
            and left not in ("-", "F", "L")
            and bottom not in ("|", "L", "J")
        ):
            possible.add("L")
        if (
            left in (".", "-", "F", "L")
            and top in (".", "|", "F", "7")
            and right not in ("-", "7", "J")
            and bottom not in ("|", "L", "J")
        ):
            possible.add("J")

        return possible

    def calc_print_time(self) -> int:
        cost_table: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

        total: int = 0
        for x, y, cell in iter(self):
            if cell in cost_table:
                pos_factor: int = 1 + x * 1000 + y
                total += cost_table[cell] * pos_factor

        return total
