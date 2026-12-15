import ast
from app.analysis.extractor.extractor_base import ExtractorBase


class ExtractorTest(ExtractorBase):
    # Extracts test function definitions from an AST

    def extract(self, source: ast.AST) -> list[ast.FunctionDef | ast.AsyncFunctionDef]:
        # Finds functions that follow common pytest naming conventions
        tests = [
            node
            for node in ast.walk(source)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name.startswith("test_")
        ]

        return tests
