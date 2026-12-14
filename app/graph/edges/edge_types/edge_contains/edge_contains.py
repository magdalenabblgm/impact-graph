from dataclasses import dataclass, field
from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


@dataclass
class EdgeContains(EdgeBase):
    # Represents a containment relationship between a file and a graph node

    source_id: str
    target_id: str
    calculator_factory: EdgeWeightCalculatorFactoryBase = field(repr=False, compare=False)
    weight: float = field(init=False)

    def __post_init__(self) -> None:
        # Calculates the edge weight using the appropriate calculator
        calculator = self.calculator_factory.create(EdgeType.CONTAINS)
        self.weight = calculator.calculate()

    @property
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        return EdgeType.CONTAINS