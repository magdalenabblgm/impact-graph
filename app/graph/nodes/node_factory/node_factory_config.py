from dataclasses import dataclass


@dataclass(frozen=True)
class NodeFactoryConfig:
    # Stores the data required to create a graph node

    file_path: str
    qualified_name: str | None = None
    start_line: int | None = None
    end_line: int | None = None