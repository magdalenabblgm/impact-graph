
from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


class EdgeCoverage(EdgeBase):
    # Represents a dependency between a function and a test

    def __init__(
        self,
        source_id: str,
        target_id: str,
        coverage_data: tuple[int, int],
        calculator_factory: EdgeWeightCalculatorFactoryBase
    ) -> None:
        # Stores the source and target node identifiers
        self._source_id = source_id
        self._target_id = target_id

        # Stores the coverage information
        self._coverage_data = coverage_data

        # Creates the calculator for coverage dependencies
        calculator = calculator_factory.create(EdgeType.COVERS)

        # Calculates the edge weight
        self._weight = calculator.calculate(self._coverage_data)

    @property
    def source_id(self) -> str:
        # Returns the id of the source node
        return self._source_id

    @property
    def target_id(self) -> str:
        # Returns the id of the target node
        return self._target_id

    @property
    def coverage_data(self) -> tuple[int, int]:
        # Returns the coverage information
        return self._coverage_data

    @property
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        return EdgeType.COVERS

    @property
    def weight(self) -> float:
        # Returns the calculated edge weight
        return self._weight
