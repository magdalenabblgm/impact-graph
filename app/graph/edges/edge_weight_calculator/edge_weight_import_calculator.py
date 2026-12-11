from collections.abc import Iterable

from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase


class EdgeImportWeightCalculator(EdgeWeightCalculatorBase):
    # Calculates weights for file import dependencies

    def calculate(self, data: Iterable[bool]) -> float:
        # Calculates the ratio of used imported symbols
        total_imports = 0
        used_imports = 0

        for is_used in data:
            total_imports += 1

            if is_used:
                used_imports += 1

        if total_imports == 0:
            return 0.0

        return self.parameters.base_import_weight * (
            used_imports / total_imports
        )