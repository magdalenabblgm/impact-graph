from pathlib import Path
import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.graph_builder.graph_builder.graph_entity_builder_base import GraphEntityBuilderBase
from app.graph.nodes.node_base import NodeBase
from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_types.edge_contains.edge_contains import EdgeContains
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


class GraphEdgeBuilder(GraphEntityBuilderBase):
    # Builds and adds all edges to the graph

    def __init__(self, edge_weight_calculator_factory: EdgeWeightCalculatorFactoryBase) -> None:
        # Stores the factory used to create edge weight calculators
        self._edge_weight_calculator_factory = edge_weight_calculator_factory

    def build(self, graph: nx.DiGraph, summary: ExtractorsSummary, node_mapping: dict[int | Path, NodeBase] | None = None) -> None:
        # Checks whether the node mapping is available
        if node_mapping is None:
            raise ValueError("Node mapping is required to build graph edges")

        # Creates containment edges between files and their nodes
        self._create_contains_edges(graph, summary, node_mapping)

    def _create_contains_edges(self, graph: nx.DiGraph, summary: ExtractorsSummary, node_mapping: dict[int | Path, NodeBase]) -> None:
        # Creates containment edges for every file
        for file_path in summary.files:
            # Gets the file node
            file_node = node_mapping[file_path]

            # Gets the functions and tests extracted from the current file
            functions = summary.functions.get(file_path, [])
            tests = summary.tests.get(file_path, [])

            # Identifies test functions to avoid creating duplicate edges
            test_ids = {id(test) for test in tests}

            # Creates edges between the file and its functions
            for function in functions:
                if id(function) in test_ids:
                    continue

                function_node = node_mapping[id(function)]

                edge = EdgeContains(source_id=file_node.node_id, target_id=function_node.node_id, calculator_factory=self._edge_weight_calculator_factory)

                self._add_edge(graph, edge)

            # Creates edges between the file and its tests
            for test in tests:
                test_node = node_mapping[id(test)]

                edge = EdgeContains(source_id=file_node.node_id, target_id=test_node.node_id, calculator_factory=self._edge_weight_calculator_factory)

                self._add_edge(graph, edge)

    def _add_edge(self, graph: nx.DiGraph, edge: EdgeBase) -> None:
        # Adds an edge and its information to the graph
        graph.add_edge(edge.source_id, edge.target_id, edge=edge, edge_type=edge.edge_type, weight=edge.weight)
