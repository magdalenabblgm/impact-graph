from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_type import NodeType


class NodeFunction(NodeBase):
    # Represents a function in the dependency graph

    def __init__(
        self,
        node_id: int,
        name: str,
        file_path: str,
        start_line: int,
        end_line: int
    ):
        self._id = node_id
        self._name = name
        self._file_path = file_path
        self._start_line = start_line
        self._end_line = end_line

    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def file_path(self) -> str:
        return self._file_path

    @property
    def start_line(self) -> int:
        return self._start_line

    @property
    def end_line(self) -> int:
        return self._end_line

    def get_node_type(self) -> NodeType:
        return NodeType.FUNCTION