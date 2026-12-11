from abc import ABC, abstractmethod

from app.graph.nodes.node_type import NodeType


class NodeBase(ABC):
    # Abstract base class for graph nodes

    @abstractmethod
    def get_node_type(self) -> NodeType:
        pass