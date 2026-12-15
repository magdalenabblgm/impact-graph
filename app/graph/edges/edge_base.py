
from abc import ABC, abstractmethod
from app.graph.edges.edge_type import EdgeType


class EdgeBase(ABC):
    # Defines the common interface of all graph edges

    @property
    @abstractmethod
    def source_id(self) -> str:
        # Returns the id of the source node
        raise NotImplementedError("Must be implemented")

    @property
    @abstractmethod
    def target_id(self) -> str:
        # Returns the id of the target node
        raise NotImplementedError("Must be implemented")

    @property
    @abstractmethod
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        raise NotImplementedError("Must be implemented")

    @property
    @abstractmethod
    def weight(self) -> float:
        # Returns the calculated edge weight
        raise NotImplementedError("Must be implemented")

    def __str__(self) -> str:
        # Returns a readable representation of the edge
        return f"{self.source_id} -[{self.edge_type.name}]-> {self.target_id}"
