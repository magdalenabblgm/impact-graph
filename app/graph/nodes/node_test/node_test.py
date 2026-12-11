from dataclasses import dataclass
from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_type import NodeType


@dataclass(frozen=True)
class NodeTest(NodeBase):
    # Represents a pytest test case

    file_path: str
    qualified_name: str
    start_line: int | None = None
    end_line: int | None = None

    @staticmethod
    def build_id(file_path: str, qualified_name: str) -> str:
        return f"test:{file_path}::{qualified_name}"

    @property
    def id(self) -> str:
        return self.build_id(self.file_path, self.qualified_name)

    @property
    def node_type(self) -> NodeType:
        return NodeType.TEST

    @property
    def pytest_node_id(self) -> str:
        # Returns the id pytest accepts on the command line

        return f"{self.file_path}::{self.qualified_name.replace('.', '::')}"

    def get_node_type(self) -> NodeType:
        return NodeType.TEST

    def __str__(self) -> str:
        return f"Test({self.pytest_node_id})"