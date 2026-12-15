import ast
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ExtractorsSummary:
    # Stores all information extracted from the repository
    # Groups the extraction results by file path

    # Stores the paths of all Python files in the repository
    files: tuple[Path, ...]

    # Stores the function definitions extracted from each file
    functions: dict[Path, list[ast.FunctionDef | ast.AsyncFunctionDef]] = field(default_factory=dict)

    # Stores the import statements extracted from each file
    imports: dict[Path, list[ast.Import | ast.ImportFrom]] = field(default_factory=dict)

    # Stores the function calls extracted from each file
    calls: dict[Path, list[ast.Call]] = field(default_factory=dict)

    # Stores the test function definitions extracted from each file
    tests: dict[Path, list[ast.FunctionDef | ast.AsyncFunctionDef]] = field(default_factory=dict)
