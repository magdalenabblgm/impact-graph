from abc import ABC, abstractmethod
from app.graph.edges.edge_weight_config import EdgeWeightConfig


class EdgeWeightCalculatorBase(ABC):
    # Defines the common interface for edge weight calculators

    def __init__(self, parameters: EdgeWeightConfig) -> None:
        # Stores the parameters used by the calculation model
        self._parameters = parameters

    @property
    def parameters(self) -> EdgeWeightConfig:
        # Returns the calculation parameters
        return self._parameters

    @abstractmethod
    def calculate(self, data) -> float:
        # Calculates the weight of an edge
        raise NotImplementedError("Must be implemented")