from app.graph.nodes.node_type import NodeType


class NodeFactoryConfig:
    # Stores the configuration required to create a graph node

    def __init__(self, node_type: NodeType, node_data: dict):
        self._node_type = node_type
        self._node_data = node_data

    @property
    def node_type(self) -> NodeType:
        return self._node_type

    @property
    def node_data(self) -> dict:
        return self._node_data