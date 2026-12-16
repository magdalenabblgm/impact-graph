from abc import ABC, abstractmethod
from pathlib import Path
import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.nodes.node_base import NodeBase


class GraphEntityBuilderBase(ABC):
    # Defines the common interface and shared context for graph builders

    def __init__(self, graph: nx.DiGraph, summary: ExtractorsSummary, graph_nodes: dict[int | Path, NodeBase]) -> None:
        # Stores the graph being constructed
        self.__graph = graph

        # Stores the extracted repository information
        self.__summary = summary

        # Stores the created graph nodes
        self.__graph_nodes = graph_nodes

    @property
    def _graph(self) -> nx.DiGraph:
        return self.__graph

    @property
    def _summary(self) -> ExtractorsSummary:
        return self.__summary

    @property
    def _graph_nodes(self) -> dict[int | Path, NodeBase]:
        return self.__graph_nodes

    @abstractmethod
    def build(self) -> None:
        # Builds and adds graph entities
        raise NotImplementedError("Must be implemented")
