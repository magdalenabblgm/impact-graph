from graph.node_function.node_function import NodeFunction
from app.graph.nodes.node_type import NodeType


class NodeTest(NodeFunction):
    # Represents a test function in the dependency graph

    def get_node_type(self) -> NodeType:
        return NodeType.TEST