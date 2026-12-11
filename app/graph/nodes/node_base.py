from abc import ABC, abstractmethod
from app.graph.nodes.node_type import NodeType


class NodeBase(ABC):
    # Defines the common interface of all graph nodes

    @property
    @abstractmethod
    def node_id(self) -> str:
        raise NotImplementedError("Must be implemented")

    @property
    @abstractmethod
    def node_type(self) -> NodeType:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def __str__(self) -> str:
        raise NotImplementedError("Must be implemented")