from collections.abc import Iterable
from app.graph.edges.edge_call_site import EdgeCallSite
from app.graph.edges.edge_weight_calculator.edge_weight_calculator_base import EdgeWeightCalculatorBase


class EdgeCallWeightCalculator(EdgeWeightCalculatorBase):
    # Calculates weights for function call dependencies

    def calculate(self, data: Iterable[EdgeCallSite]) -> float:
        # Combines call site probabilities using the Noisy-OR formula
        no_propagation = 1.0

        for call_site in data:
            probability = self._parameters.base_call_probability

            # Reduces the probability for conditional calls
            if call_site.conditional:
                probability *= self._parameters.conditional_factor

            # Reduces the probability for exception-protected calls
            if call_site.exception_guarded:
                probability *= self._parameters.exception_guarded_factor

            no_propagation *= 1.0 - probability

        return 1.0 - no_propagation