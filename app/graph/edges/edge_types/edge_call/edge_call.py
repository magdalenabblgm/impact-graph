from dataclasses import dataclass, field
from collections.abc import Iterable

from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_call_site import EdgeCallSite
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


@dataclass
class EdgeCall(EdgeBase):
    # Represents a dependency between two functions through function calls

    source_id: str
    target_id: str
    call_sites: tuple[EdgeCallSite, ...]
    calculator_factory: EdgeWeightCalculatorFactoryBase = field(repr=False, compare=False)
    weight: float = field(init=False)

    def __post_init__(self) -> None:
        # Calculates the edge weight using the appropriate calculator
        calculator = self.calculator_factory.create(EdgeType.CALLS)
        self.weight = calculator.calculate(self.call_sites)

    @property
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        return EdgeType.CALLS