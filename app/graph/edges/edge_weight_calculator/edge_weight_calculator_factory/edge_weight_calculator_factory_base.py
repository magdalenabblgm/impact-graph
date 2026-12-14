from abc import ABC, abstractmethod
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase


class EdgeWeightCalculatorFactoryBase(ABC):
    # Defines the common interface for edge weight calculator factories

    @abstractmethod
    def create(self, edge_type: EdgeType) -> EdgeWeightCalculatorBase:
        # Creates a calculator according to the edge type
        raise NotImplementedError("Must be implemented")
