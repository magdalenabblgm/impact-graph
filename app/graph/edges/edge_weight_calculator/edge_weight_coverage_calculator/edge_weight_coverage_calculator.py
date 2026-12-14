from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase


class EdgeCoverageWeightCalculator(EdgeWeightCalculatorBase):
    # Calculates weights for function test coverage dependencies

    def calculate(self, data: tuple[int, int]) -> float:
        # Calculates the ratio of executed lines
        executed_lines, total_lines = data

        if total_lines == 0:
            return 0.0

        return self._parameters.base_coverage_weight * (
            executed_lines / total_lines
        )