from abc import ABC, abstractmethod

from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_factory.node_factory_config import NodeFactoryConfig


class NodeFactoryBase(ABC):
    # Abstract factory for creating graph nodes

    @abstractmethod
    def create_node(self, config: NodeFactoryConfig) -> NodeBase:
        pass