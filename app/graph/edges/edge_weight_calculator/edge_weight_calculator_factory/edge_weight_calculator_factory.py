
from app.graph.edges.edge_type import EdgeType
from app.graph.edges.edge_weight_config import EdgeWeightConfig
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_factory.edge_weight_calculator_factory_base import EdgeWeightCalculatorFactoryBase
from app.graph.edges.edge_weight_calculator.edge_weight_call_calculator.edge_weight_call_calculator import EdgeCallWeightCalculator
from app.graph.edges.edge_weight_calculator.edge_weight_coverage_calculator.edge_weight_coverage_calculator import EdgeCoverageWeightCalculator
from app.graph.edges.edge_weight_calculator.edge_weight_import_calculator.edge_weight_import_calculator import EdgeImportWeightCalculator
from app.graph.edges.edge_weight_calculator.edge_weight_contains_calculator.edge_weight_contains_calculator import EdgeContainsWeightCalculator

class EdgeWeightCalculatorFactory(EdgeWeightCalculatorFactoryBase):
    # Creates edge weight calculators according to their dependency type

    def __init__(self, parameters: EdgeWeightConfig) -> None:
        # Stores the parameters shared by the calculators
        self._parameters = parameters

    def create(self, edge_type: EdgeType) -> EdgeWeightCalculatorBase:
        # Creates the appropriate calculator
        if edge_type == EdgeType.CALLS:
            return EdgeCallWeightCalculator(self._parameters)

        if edge_type == EdgeType.COVERS:
            return EdgeCoverageWeightCalculator(self._parameters)

        if edge_type == EdgeType.IMPORTS:
            return EdgeImportWeightCalculator(self._parameters)

        if edge_type == EdgeType.CONTAINS:
            return EdgeContainsWeightCalculator(self._parameters)

        raise ValueError(f"Unknown edge type: {edge_type}")
