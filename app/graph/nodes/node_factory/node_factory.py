from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_type import NodeType
from app.graph.nodes.node_factory.node_factory_base import NodeFactoryBase
from app.graph.nodes.node_factory.node_factory_config import NodeFactoryConfig

from graph.node_file.node_file import NodeFile
from graph.node_function.node_function import NodeFunction
from graph.node_test.node_test import NodeTest


class NodeFactory(NodeFactoryBase):
    # Creates graph nodes based on their type

    def create_node(self, config: NodeFactoryConfig) -> NodeBase:
        node_type = config.node_type
        node_data = config.node_data

        if node_type == NodeType.FILE:
            return NodeFile(**node_data)

        elif node_type == NodeType.FUNCTION:
            return NodeFunction(**node_data)

        elif node_type == NodeType.TEST:
            return NodeTest(**node_data)

        raise ValueError(f"Unsupported node type: {node_type}")