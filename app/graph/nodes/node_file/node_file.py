from dataclasses import dataclass

from app.graph.nodes import NodeBase, NodeType


@dataclass(frozen=True)
class NodeFile(NodeBase):
    # Represents a Python file in the analysed repository

    file_path: str

    @staticmethod
    def build_id(file_path: str) -> str:
        # Creates a unique identifier for the file
        return f"file:{file_path}"

    @property
    def node_id(self) -> str:
        # Returns the unique identifier of the file
        return self.build_id(self.file_path)

    @property
    def node_type(self) -> NodeType:
        # Returns the type of the graph node
        return NodeType.FILE

    def __str__(self) -> str:
        # Returns a readable representation of the file
        return f"File({self.file_path})"