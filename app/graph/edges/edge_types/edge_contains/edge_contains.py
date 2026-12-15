from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


class EdgeContains(EdgeBase):
    # Represents a containment relationship between a file and a graph node

    def __init__(
        self,
        source_id: str,
        target_id: str,
        calculator_factory: EdgeWeightCalculatorFactoryBase
    ) -> None:
        # Stores the source and target node identifiers
        self._source_id = source_id
        self._target_id = target_id

        # Creates the calculator for containment dependencies
        calculator = calculator_factory.create(EdgeType.CONTAINS)

        # Calculates the edge weight
        self._weight = calculator.calculate()

    @property
    def source_id(self) -> str:
        # Returns the id of the source node
        return self._source_id

    @property
    def target_id(self) -> str:
        # Returns the id of the target node
        return self._target_id

    @property
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        return EdgeType.CONTAINS

    @property
    def weight(self) -> float:
        # Returns the calculated edge weight
        return self._weight
