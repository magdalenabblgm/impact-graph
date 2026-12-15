import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.graph_builder.graph_node_builder.graph_node_builder import GraphNodeBuilder
from app.graph.graph_builder.graph_edge_builder.graph_edge_builder import GraphEdgeBuilder


class GraphBuilder:
    # Coordinates the graph construction process

    def __init__(self, node_builder: GraphNodeBuilder, edge_builder: GraphEdgeBuilder) -> None:
        # Stores the builders responsible for graph nodes and edges
        self._node_builder = node_builder
        self._edge_builder = edge_builder

    def build(self, summary: ExtractorsSummary) -> nx.DiGraph:
        # Creates an empty directed graph
        graph = nx.DiGraph()

        # Creates all graph nodes
        node_mapping = self._node_builder.build(graph, summary)

        # Creates all graph edges
        self._edge_builder.build(graph, summary, node_mapping)

        return graph
