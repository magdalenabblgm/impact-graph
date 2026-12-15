import ast
from pathlib import Path
import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.graph_builder.graph_builder.graph_entity_builder_base import GraphEntityBuilderBase
from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_type import NodeType
from app.graph.nodes.node_factory.node_factory_base import NodeFactoryBase
from app.graph.nodes.node_factory.node_factory_config import NodeFactoryConfig


class GraphNodeBuilder(GraphEntityBuilderBase):
    # Builds and adds all nodes to the graph

    def __init__(self, node_factory: NodeFactoryBase) -> None:
        # Stores the factory used to create graph nodes
        self._node_factory = node_factory

    def build(self, graph: nx.DiGraph, summary: ExtractorsSummary, node_mapping: dict[int | Path, NodeBase] | None = None) -> dict[int | Path, NodeBase]:
        # Stores the created nodes using file paths and AST object identities
        node_mapping = {}

        # Creates nodes for every Python file
        for file_path in summary.files:
            file_node = self._create_file_node(file_path)

            self._add_node(graph, file_node)
            node_mapping[file_path] = file_node

            # Gets the functions and tests extracted from the current file
            functions = summary.functions.get(file_path, [])
            tests = summary.tests.get(file_path, [])

            # Identifies test functions to avoid creating duplicate nodes
            test_ids = {id(test) for test in tests}

            # Creates function nodes
            for function in functions:
                if id(function) in test_ids:
                    continue

                function_node = self._create_function_node(file_path, function)

                self._add_node(graph, function_node)
                node_mapping[id(function)] = function_node

            # Creates test nodes
            for test in tests:
                test_node = self._create_test_node(file_path, test)

                self._add_node(graph, test_node)
                node_mapping[id(test)] = test_node

        return node_mapping

    def _create_file_node(self, file_path: Path) -> NodeBase:
        # Creates a file node using the node factory
        config = NodeFactoryConfig(file_path=str(file_path))

        return self._node_factory.create(NodeType.FILE, config)

    def _create_function_node(self, file_path: Path, function: ast.FunctionDef | ast.AsyncFunctionDef) -> NodeBase:
        # Creates a function node using the node factory
        config = NodeFactoryConfig(file_path=str(file_path), qualified_name=function.name, start_line=function.lineno, end_line=function.end_lineno)

        return self._node_factory.create(NodeType.FUNCTION, config)

    def _create_test_node(self, file_path: Path, test: ast.FunctionDef | ast.AsyncFunctionDef) -> NodeBase:
        # Creates a test node using the node factory
        config = NodeFactoryConfig(file_path=str(file_path), qualified_name=test.name, start_line=test.lineno, end_line=test.end_lineno)

        return self._node_factory.create(NodeType.TEST, config)

    def _add_node(self, graph: nx.DiGraph, node: NodeBase) -> None:
        # Adds a node and its information to the graph
        graph.add_node(node.node_id, node=node, node_type=node.node_type)
