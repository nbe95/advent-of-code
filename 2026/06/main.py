"""Advent of Code - 2026-12-06"""

import sys

from light_graph import LightGraph
from light_grid import LightGrid


def main() -> int:
    with open(sys.path[0] + "/input.txt", "r") as handle:
        graph: LightGraph = LightGraph.from_lines(handle.readlines())

        print(
            f"Read light grid consisting of {graph.num_lights} lights and "
            f"{graph.num_connections} connections between them."
        )
        print(f"The node in the grid's center is {graph.get_center()}.")

        grid: LightGrid = graph.to_grid()
        fixed = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        print(f"With the grid correctly aligned, light 2026 sits at {grid.locate(2026, fixed)}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
