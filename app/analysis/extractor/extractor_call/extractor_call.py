import ast
from app.analysis.extractor.extractor_base import ExtractorBase


class ExtractorCall(ExtractorBase):
    # Extracts function calls from an AST

    def extract(self, source: ast.AST) -> list[ast.Call]:
        # Finds all function call expressions in the AST
        calls = [
            node
            for node in ast.walk(source)
            if isinstance(node, ast.Call)
        ]

        return calls
