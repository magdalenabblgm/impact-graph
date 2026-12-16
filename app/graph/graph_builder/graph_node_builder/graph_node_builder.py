from pathlib import Path
import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.graph_builder.graph_builder.graph_entity_builder_base import GraphEntityBuilderBase
from app.graph.nodes.node_base import NodeBase
from app.graph.nodes.node_factory.node_factory_base import NodeFactoryBase


class GraphNodeBuilder(GraphEntityBuilderBase):
    # Builds and adds all nodes to the graph

    def __init__(self, graph: nx.DiGraph, summary: ExtractorsSummary, graph_nodes: dict[int | Path, NodeBase], node_factory: NodeFactoryBase) -> None:
        # Initializes the shared graph building context
        super().__init__(graph, summary, graph_nodes)

        # Stores the factory used to create graph nodes
        self.__node_factory = node_factory

    def build(self) -> None:
        # Node creation logic will be implemented in the next step
        raise NotImplementedError("Not implemented yet")
