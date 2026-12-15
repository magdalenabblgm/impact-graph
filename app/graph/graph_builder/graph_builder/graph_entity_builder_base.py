from abc import ABC, abstractmethod
from pathlib import Path
import networkx as nx
from app.analysis.extractor.extractor_summary import ExtractorsSummary
from app.graph.nodes.node_base import NodeBase


class GraphEntityBuilderBase(ABC):
    # Defines the common interface for graph entity builders

    @abstractmethod
    def build(self, graph: nx.DiGraph, summary: ExtractorsSummary, node_mapping: dict[int | Path, NodeBase] | None = None) -> dict[int | Path, NodeBase] | None:
        # Builds and adds graph entities
        raise NotImplementedError("Must be implemented")
