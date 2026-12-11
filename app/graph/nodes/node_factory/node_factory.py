from app.graph.nodes import NodeBase, NodeType
from app.graph.nodes.node_file import NodeFile
from app.graph.nodes.node_function import NodeFunction
from app.graph.nodes.node_test import NodeTest
from app.graph.nodes.node_factory.node_factory_base import NodeFactoryBase
from app.graph.nodes.node_factory.node_factory_config import NodeFactoryConfig


class NodeFactory(NodeFactoryBase):
    # Creates concrete graph nodes based on their type

    def create(self, node_type: NodeType, config: NodeFactoryConfig) -> NodeBase:
        # Extracts the node data from the configuration
        file_path = config.file_path
        qualified_name = config.qualified_name
        start_line = config.start_line
        end_line = config.end_line

        # Creates a file node
        if node_type == NodeType.FILE:
            return NodeFile(file_path)

        # Checks whether the function name is available
        if qualified_name is None:
            raise ValueError("Qualified name is required for callable nodes")

        # Creates a function node
        if node_type == NodeType.FUNCTION:
            return NodeFunction(
                file_path,
                qualified_name,
                start_line,
                end_line
            )

        # Creates a test node
        if node_type == NodeType.TEST:
            return NodeTest(
                file_path,
                qualified_name,
                start_line,
                end_line
            )

        # Rejects unsupported node types
        raise ValueError(f"Unsupported node type: {node_type}")