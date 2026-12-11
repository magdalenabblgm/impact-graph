from app.graph.edge.edge_type import EdgeType


class DependencyEdge:
    # Represents a dependency between two graph nodes

    def __init__(
        self,
        source_id: int,
        target_id: int,
        edge_type: EdgeType,
        weight: float = 0.0
    ):
        self._source_id = source_id
        self._target_id = target_id
        self._edge_type = edge_type
        self._weight = weight

    @property
    def source_id(self) -> int:
        return self._source_id

    @property
    def target_id(self) -> int:
        return self._target_id

    @property
    def edge_type(self) -> EdgeType:
        return self._edge_type

    @property
    def weight(self) -> float:
        return self._weight

    def update_weight(self, weight: float):
        # Updates the edge weight

        if weight < 0:
            raise ValueError("Edge weight cannot be negative")

        self._weight = weight