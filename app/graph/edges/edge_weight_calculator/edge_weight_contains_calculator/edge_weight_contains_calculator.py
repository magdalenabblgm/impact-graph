from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase


class EdgeContainsWeightCalculator(EdgeWeightCalculatorBase):
    # Calculates weights for file containment dependencies

    def calculate(self, data=None) -> float:
        # Returns the configured weight for a containment dependency
        return self._parameters.base_contains_weight