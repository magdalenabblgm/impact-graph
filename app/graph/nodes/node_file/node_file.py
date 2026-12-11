from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_type import NodeType


class NodeFile(NodeBase):
    # Represents a Python file in the dependency graph

    def __init__(self, node_id: int, file_path: str):
        self._id = node_id
        self._file_path = file_path

    @property
    def id(self) -> int:
        return self._id

    @property
    def file_path(self) -> str:
        return self._file_path

    def get_node_type(self) -> NodeType:
        return NodeType.FILE