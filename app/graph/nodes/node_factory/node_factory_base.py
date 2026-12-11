from abc import ABC, abstractmethod
from app.graph.nodes import NodeBase, NodeType
from app.graph.nodes.node_factory.node_factory_config import NodeFactoryConfig


class NodeFactoryBase(ABC):
    # Defines the interface for creating graph nodes

    @abstractmethod
    def create(self, node_type: NodeType, config: NodeFactoryConfig) -> NodeBase:
        # Creates a node of the specified type
        raise NotImplementedError("Must be implemented")