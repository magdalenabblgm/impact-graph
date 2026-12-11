from enum import IntEnum


class NodeType(IntEnum):
    # Defines the available graph node types

    FILE = 0
    FUNCTION = 1
    TEST = 2