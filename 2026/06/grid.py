import networkx as nx


class LightGrid:

    def __init__(self, lights_and_connections: dict[int, list[int]]) -> None:
        self._graph: nx.Graph = nx.Graph()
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
    def from_lines(cls, lines: list[str]) -> "LightGrid":
        lights_and_connections: dict[int, list[int]] = {}
        for line in lines:
            light_id, connected = line.split("-")
            lights_and_connections.update({int(light_id): [int(i) for i in connected.split(",")]})
        return cls(lights_and_connections)

    def get_center(self) -> int:
        return nx.center(self._graph)[0]
