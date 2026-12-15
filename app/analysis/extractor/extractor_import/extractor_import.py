import ast
from app.analysis.extractor.extractor_base import ExtractorBase


class ExtractorImport(ExtractorBase):
    # Extracts import statements from an AST

    def extract(self, source: ast.AST) -> list[ast.Import | ast.ImportFrom]:
        # Finds all import statements in the AST
        imports = [
            node
            for node in ast.walk(source)
            if isinstance(node, (ast.Import, ast.ImportFrom))
        ]

        return imports
