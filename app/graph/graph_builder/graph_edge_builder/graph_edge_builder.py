from pathlib import Path
import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.graph_builder.graph_builder.graph_entity_builder_base import GraphEntityBuilderBase
from app.graph.nodes.node_base import NodeBase
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


class GraphEdgeBuilder(GraphEntityBuilderBase):
    # Builds and adds all edges to the graph

    def __init__(self, graph: nx.DiGraph, summary: ExtractorsSummary, graph_nodes: dict[int | Path, NodeBase], edge_weight_calculator_factory: EdgeWeightCalculatorFactoryBase) -> None:
        # Initializes the shared graph building context
        super().__init__(graph, summary, graph_nodes)

        # Stores the factory used to create edge weight calculators
        self.__edge_weight_calculator_factory = edge_weight_calculator_factory

    def build(self) -> None:
        # Edge creation logic will be implemented in the following steps
        raise NotImplementedError("Not implemented yet")
