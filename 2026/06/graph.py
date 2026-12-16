import networkx as nx
from light_grid import LightGrid


class LightGraph:

    def __init__(self, lights_and_connections: dict[int, list[int]]) -> None:
        self._graph: nx.Graph[int] = nx.Graph()
        self._graph.add_nodes_from(lights_and_connections.keys())
        for light, connections in lights_and_connections.items():
            self._graph.add_edges_from([(light, c) for c in connections])

    @property
    def num_lights(self) -> int:
        return self._graph.number_of_nodes()

    @property
    def num_connections(self) -> int:
        return self._graph.number_of_edges()

    @classmethod
    def from_lines(cls, lines: list[str]) -> "LightGraph":
        lights_and_connections: dict[int, list[int]] = {}
        for line in lines:
            light_id, connected = line.split("-")
            lights_and_connections.update({int(light_id): [int(i) for i in connected.split(",")]})
        return cls(lights_and_connections)

    def get_center(self) -> int:
        return nx.center(self._graph)[0]

    def to_grid(self) -> LightGrid:
        # Find corners in order to generate an actual grid
        corners: list[int] = [n for n in self._graph if self._graph.degree(n) == 2]
        first_corner: int = corners[0]
        nearest_corner: int = min(
            corners[1:], key=lambda n: nx.shortest_path_length(self._graph, first_corner, n)
        )

        # First row (or column)
        grid: list[list[int]] = [nx.shortest_path(self._graph, first_corner, nearest_corner)]
        visited: set[int] = set(grid[0])

        # Fill up all remaining rows iteratively (each node has only one neighbor adjacent and not
        # visited yet)
        while len(visited) < len(self._graph):
            next_row: list[int] = [
                next(neighbor for neighbor in self._graph[n] if neighbor not in visited)
                for n in grid[-1]
            ]
            grid.append(next_row)
            visited.update(next_row)

        return LightGrid(grid)
