from dataclasses import dataclass
from app.graph.nodes import NodeBase, NodeType


@dataclass(frozen=True)
class NodeFunction(NodeBase):
    # Represents a function or method in the analysed repository

    file_path: str
    qualified_name: str
    start_line: int | None = None
    end_line: int | None = None

    @staticmethod
    def build_id(file_path: str, qualified_name: str) -> str:
        # Creates a unique identifier for the function
        return f"function:{file_path}::{qualified_name}"

    @property
    def node_id(self) -> str:
        # Returns the unique identifier of the function
        return self.build_id(self.file_path, self.qualified_name)

    @property
    def node_type(self) -> NodeType:
        # Returns the type of the graph node
        return NodeType.FUNCTION

    @property
    def name(self) -> str:
        # Returns only the function name without its parent scope
        return self.qualified_name.rsplit(".", 1)[-1]

    def __str__(self) -> str:
        # Returns a readable representation of the function
        return f"Function({self.file_path}::{self.qualified_name})"