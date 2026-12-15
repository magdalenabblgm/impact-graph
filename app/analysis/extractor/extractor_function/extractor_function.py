import ast
from app.analysis.extractor.extractor_base import ExtractorBase


class ExtractorFunction(ExtractorBase):
    # Extracts function definitions from an AST

    def extract(self, source: ast.AST) -> list[ast.FunctionDef | ast.AsyncFunctionDef]:
        # Finds all function definitions in the AST
        functions = [
            node
            for node in ast.walk(source)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        ]

        return functions
