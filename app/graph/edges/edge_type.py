from enum import IntEnum


class EdgeType(IntEnum):
    # Defines the available graph edge types

    IMPORTS = 0
    CALLS = 1
    COVERS = 2
    CONTAINS = 3