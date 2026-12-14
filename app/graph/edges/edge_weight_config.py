
from dataclasses import dataclass


@dataclass(frozen=True)
class EdgeWeightConfig:
    # Stores the parameters used by the edge weight calculation models

    # CALLS: First base probability that a failure propagates after one function call
    base_call_probability: float = 0.9

    # CALLS: Reduces propagation probability for calls inside conditional blocks
    conditional_factor: float = 0.6

    # CALLS: Reduces propagation probability for calls protected by exception handlers
    exception_guarded_factor: float = 0.35

    # IMPORTS: Base weight assigned to an import dependency
    base_import_weight: float = 0.5

    # COVERS: Base weight assigned to a connection between a function and a test
    base_coverage_weight: float = 0.5

    # CONTAINS: Base weight assigned to a file containment dependency
    base_contains_weight: float = 1.0
