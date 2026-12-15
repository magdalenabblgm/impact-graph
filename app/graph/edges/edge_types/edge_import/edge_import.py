
from app.graph.edges.edge_base import EdgeBase
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase


class EdgeImport(EdgeBase):
    # Represents a dependency between two files through imports

    def __init__(
        self,
        source_id: str,
        target_id: str,
        used_imports: tuple[bool, ...],
        calculator_factory: EdgeWeightCalculatorFactoryBase
    ) -> None:
        # Stores the source and target node identifiers
        self._source_id = source_id
        self._target_id = target_id

        # Stores whether each imported element is used
        self._used_imports = tuple(used_imports)

        # Creates the calculator for import dependencies
        calculator = calculator_factory.create(EdgeType.IMPORTS)

        # Calculates the edge weight
        self._weight = calculator.calculate(self._used_imports)

    @property
    def source_id(self) -> str:
        # Returns the id of the source node
        return self._source_id

    @property
    def target_id(self) -> str:
        # Returns the id of the target node
        return self._target_id

    @property
    def used_imports(self) -> tuple[bool, ...]:
        # Returns the usage information for imported elements
        return self._used_imports

    @property
    def edge_type(self) -> EdgeType:
        # Returns the type of the edge
        return EdgeType.IMPORTS

    @property
    def weight(self) -> float:
        # Returns the calculated edge weight
        return self._weight
