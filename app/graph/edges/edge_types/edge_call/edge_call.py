from collections.abc import Iterable
from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_call_site import EdgeCallSite
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


class EdgeCall(EdgeBase):
    # Represents a dependency between two functions through function calls

    def __init__(
        self,
        source_id: str,
        target_id: str,
        call_sites: Iterable[EdgeCallSite],
        calculator_factory: EdgeWeightCalculatorFactoryBase
    ) -> None:
        # Stores the source and target node identifiers
        self._source_id = source_id
        self._target_id = target_id

        # Stores all occurrences of calls between the functions
        self._call_sites = tuple(call_sites)

        # Creates the calculator for call dependencies
        calculator = calculator_factory.create(EdgeType.CALLS)

        # Calculates the edge weight
        self._weight = calculator.calculate(self._call_sites)

    @property
    def source_id(self) -> str:
        # Returns the id of the source node
        return self._source_id

    @property
    def target_id(self) -> str:
        # Returns the id of the target node
        return self._target_id

    @property
    def call_sites(self) -> tuple[EdgeCallSite, ...]:
        # Returns all occurrences of calls between the functions
        return self._call_sites

    @property
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        return EdgeType.CALLS

    @property
    def weight(self) -> float:
        # Returns the calculated edge weight
        return self._weight
